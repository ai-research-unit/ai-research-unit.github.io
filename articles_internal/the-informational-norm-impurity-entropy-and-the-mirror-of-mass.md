# __The Informational Norm: Impurity, Entropy and the Mirror of Mass__

## Introduction

**The claim.** One form, $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, measures the interval on the material sector and the impurity of a state on the informational one. It is the same algebraic expression on both, it is real on both once a sector is fixed, and it is indefinite on both. What changes between the sectors is not the expression. It is the real four-plane it is read on, and that plane is fixed by which coefficient carries the one $i$.

**The symbol.** The corpus writes the quaternionic norm $\langle\cdot\rangle_{\natural}$; this article writes $N$ for it, as the physics articles do, and the two names are one object. $N$ is the norm before any representation is chosen, and it is read in $\langle\cdot\rangle_{\natural}$; the word *determinant* is written where its carrier is named, the $2\times2$ image $\mathsf M_2(\tilde Q)$ being the standard one.

**What it measures on a state.** $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$ on the normalised slice. It is zero exactly on the pure states, it is largest at the maximally mixed state, and the entropy of the state is a function of it and of nothing else. High $N$ means low information: the quantity is a deficit and not a content.

**Why it is not a probability.** $N$ vanishes on nonzero elements and changes sign on them. A probability needs positivity, and $N$ has none. The positive-definite form of the sector is the Hermitian form $\langle\cdot,\cdot\rangle_{*}$, with $\mathcal H=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ the sum of the squared moduli of the four coefficients, and it is the one that carries probabilities. On the slice the two are affinely related, so no number is lost by using either, but the names must not be exchanged.

**Why it is the ledger entry.** $N$ multiplies under composition, $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, and it is unchanged by congruence with an element of norm one. The Hermitian form $\mathcal H$ does neither. Multiplicativity is the property that separates the norm from the doubled scalar part, and it is the whole reason the conservation law is written with $N$.

**What this article is.** An internal consolidation of the informational side of $N$: the form and the two sectors, the state slice, the picture of that slice inside the cone, the boundary both sectors share, the thermal path across it, four remarks on what that reading cannot supply, the four readings the corpus gives of it, the multiplicativity that makes it a ledger entry, the duality with mass, two traps, a statement of what is forced by the algebra and what is a dictionary, and an inventory of the articles the subject still owes. It is an audit, and the corpus is unchanged by it.

**What was recomputed for it, and what passed.** The multiplicativity $N(AB)=N(A)N(B)$ on two hundred random biquaternions, zero failures, worst error $7.1\times10^{-14}$. The invariance $N(U\tilde QU^{*})=N(\tilde Q)$ under $U^{*}U=e_t$ on one hundred draws, zero failures, worst error $7.7\times10^{-13}$. The identity $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ on two hundred draws, zero failures, worst error $2.0\times10^{-15}$. The state-slice table at four radii, against the closed forms for the linear entropy, the spectral entropy and the concurrence, exact. The multiplicativity failure of $\mathcal H$, two hundred of two hundred, worst error $186$.

## The Form, and the Mirror

### The Informational Sector

**An element of $\mathbb{B}_{\Psi}$ is Hermitian: its scalar part is real and its vector part is purely imaginary.** Write

$$
\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi,\qquad h_t\in\mathbb{R},\ \vec h_\Psi\in\mathbb{R}^{3},
$$

with the factor $i$ on the vector part in the Hermitian basis. The quaternionic norm is then

$$
N(\tilde H_\Psi)=\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}=h_t^{2}-h_x'{}^{2}-h_y'{}^{2}-h_z'{}^{2}.
$$

**One plus and three minus.** The scalar coefficient is real, so its square is positive. Each vector coefficient carries the one $i$, so its square is negative. That count is the inertia $(1,3)$, and written as one integer it is the excess $\sigma=1-3=-2$. On the material sector the count is $(3,1)$ and $\sigma=3-1=+2$, so the sign of $\sigma$ is the sector label. Neither number is a property of the metric, and neither is written on it.

### The Material Sector

**The same expression on the material sector is the interval.** There the element is anti-Hermitian and reads

$$
\tilde P_\Phi=iE\,e_t+\vec p,\qquad \vec p\in\mathbb{R}^{3},
$$

so the same sum of squares gives

$$
\tilde P_\Phi\tilde P_\Phi^{\natural}=N(\tilde P_\Phi)
=\Bigl(iE\Bigr)^{2}+\lvert\vec p\rvert^{2}
=-E^{2}+\lvert\vec p\rvert^{2}.
$$

**The norm is the only symbol the display needs.** On shell it is $N=-m^{2}$, which is the mass-shell condition $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^{2}$, and the sign is legible without a gloss: the coefficient carries the $i$, so the $i^{2}$ of $Q_t=iE$ is on the page.

**The norm is the only symbol for that number, here and in the two conventions articles.** A second letter would place a minus between two real squares with no $i$ in view, so the display alone would not show where the sign comes from, and read apart from its bridge sentence it would look like a second metric. The series has one metric, $\delta_{{\imath}{\jmath}}$, and it writes the norm.

The inertia there is $(3,1)$.

**The minus belongs to the coordinate and not to a metric.** There is one metric in the series, $\delta_{{\imath}{\jmath}}=(1,1,1,1)$ with four coefficients $+1$, and the expression $\sum_{\imath} Q_{\imath}^{2}$ is the same on both sectors. What differs is which coefficient carries the $i$: the scalar one on the material side, the vector ones on the informational side. The corpus states the rule in *Frame and Metric Conventions*: the minus *is the square of the one $i$ of $Q_t=i q'_t$, which is $i^2=-1$ on the time slot*.

**The word that used to name a count of signs is retired.** *Frame and Metric Conventions* gives it a rule of its own, the ninth: an object with four equal coefficients has nothing to sign, the count of directions is the **inertia** $(n,m,r)$ of a form, and the single integer is the **excess** $\sigma=n-m$. A sentence that gives the metric a count has attached the count to the wrong object. This article therefore writes inertia and excess, and no other word for a count of directions.

### The Switch Is Multiplication by $i$

**The two sectors are exchanged by the central imaginary.** For any element,

$$
N(i\tilde Q)=i^{2}N(\tilde Q)=-N(\tilde Q),
$$

because $i$ is central and its square is $-1$. So an informational element that is the $i$-multiple of a material one carries the opposite value:

$$
N(i\tilde P_\Phi)=-N(\tilde P_\Phi)=+m^{2}.
$$

**The mirror statement, in words.** An informational element carries the mass squared of its material mirror, with a plus sign. On shell the material element has $N=-m^{2}$ and its mirror has $N=+m^{2}$. The two are one number and one sign, and the sign says which sector the element lives in.

**The corpus's own phrasing.** *Energy and Information* writes that the quaternionic form *is indefinite on both sectors and has inertia $(3,1)$ on $\mathbb{B}_{\Phi}$ and $(1,3)$ on $\mathbb{B}_{\Psi}$*. That is the statement of this section, in the vocabulary of forms.

**One precision, because the loose reading is a real trap.** It is not one fixed real quadratic form carrying two inertias on one space; Sylvester's law forbids that. It is one algebraic expression, $\sum_{\imath} Q_{\imath}^{2}$, read on two different real four-planes related by multiplication by $i$, which reverses its sign. The correct sentences are *the form has inertia $(1,3)$ on $\mathbb{B}_{\Psi}$* and *the switch is $N(i\tilde Q)=-N(\tilde Q)$*. A sentence that says the metric changes anything has named the wrong carrier: the metric is one, and the sign is on the coordinate.

## Why It Is Not the Probability Norm

**$N$ is indefinite, and that is disqualifying.** A form that carries a probability must be non-negative on every element of the cone and zero only at the origin. $N$ fails both: it vanishes on every nonzero zero divisor, and it takes both signs on the sector.

**The zero set is not a measure-zero accident.** On $\mathbb{B}_{\Psi}$ the condition $N=0$ is $h_t=\lvert\vec h_\Psi\rvert$, a cone of real dimension three. Every element of that cone is nonzero and every one has $N=0$. A probability that is zero on a three-dimensional set of nonzero states is not a probability.

**The positive form is the Hermitian one.** $\mathcal H(\tilde Q)=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ is positive definite on the whole algebra, of inertia $(4,0)$, and it is the form that carries the Born weight. The corpus states the division of labour plainly: *The plain and the quaternionic forms are not positive, so neither can be carried by a positive factor at all.*

**On the slice the two forms differ by a constant and a sign.**

$$
\mathcal H=\tfrac14\bigl(1+\lvert\vec s_\Psi\rvert^{2}\bigr),\qquad N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr),\qquad \mathcal H+N=\tfrac12 .
$$

**That sum is the whole content of the "two names" warning.** The two forms are affinely related on the slice, so a computation may use either and be right about the number. But $\mathcal H$ rises where information rises and $N$ rises where information falls, and a sentence that swaps the names inverts the physics while keeping the arithmetic.

## The State Slice

**A state is a positive element whose doubled scalar part is one.**

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),\qquad \lvert\vec s_\Psi\rvert\le1,\qquad 2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1 .
$$

**The letter is $\vec s_\Psi$, the Bloch vector, and not $\vec r$.** The corpus writes the state as $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert\le1$, and this section reads the corpus's vector with the corpus's range: the factor $\tfrac12$ outside the bracket carries the normalisation, not the radius. The letter $r$ is already spent on the material coordinate, $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$, whose vector part is $\vec r_\Phi$ and whose bare $\vec r$ is the position in a plane wave. Two objects on one glyph is what *Index and Notation Conventions* forbids — *a letter that names two objects is renamed, not relabelled* — so the state's vector keeps its own letter, and every magnitude below is the Bloch one.

The number $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi$ is the normalisation. An element is read in $\mathrm{Sc}$; the factor two is the dimension of the $2\times2$ image, where the same number is the matrix trace. The word *trace* in this series belongs to that image, and a sentence that applies it to an element has moved the factor onto the wrong object.

Its two eigenvalues are $\lambda_\pm=\tfrac12\bigl(1\pm\lvert\vec s_\Psi\rvert\bigr)$, and their product is the norm:

$$
\lambda_+\lambda_-=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=N(\tilde{Ϛ}_\Psi).
$$

### What the Eigenvalues Are, and How They Are Found

**An eigenvalue is a root of one quadratic, and the quadratic is the element's own.** The spectral problem in this algebra is $\tilde{Ϛ}_\Psi\tilde\Xi=\lambda\tilde\Xi$ with $\tilde\Xi$ a nonzero element of the carrier $S\cong\mathbb{C}^{2}$. In the $2\times2$ image it is the ordinary eigenvalue problem of $\mathsf{M}_2(\tilde{Ϛ}_\Psi)$, whose characteristic polynomial is the one *Energy and Information* states for a general element:

$$
\lambda^{2}-\bigl(2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi\bigr)\lambda+N(\tilde{Ϛ}_\Psi)=0 .
$$

**The two coefficients are the normalisation and the norm, and that is Vieta.** The roots sum to $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi$ and multiply to $N(\tilde{Ϛ}_\Psi)$. So the convention $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ says the eigenvalues sum to one, and $N$ is the product of the eigenvalues because it is the determinant of left multiplication. Neither statement is an extra fact about states: they are the trace and the determinant of a $2\times2$ matrix read in the algebra's own letters.

**On the slice the discriminant is a perfect square, so no root survives.** With $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ and $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$,

$$
1-4N=1-\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=\lvert\vec s_\Psi\rvert^{2},
$$

and the quadratic formula collapses:

$$
\lambda_\pm=\frac{1\pm\sqrt{1-4N}}{2}=\tfrac12\bigl(1\pm\lvert\vec s_\Psi\rvert\bigr) .
$$

**The roots are weights of idempotents, not numbers read off a matrix.** The algebraic accident $(i\vec u)^{2}=e_t$ for a unit $\vec u$ — the proof of the spectral theorem in *States, Observables and the Born Weight* — gives two Hermitian idempotents per axis:

$$
\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+ i\vec u\bigr),\qquad
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
,\qquad 
\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t- i\vec u\bigr),\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
$$

**The state is one axis and two weights, and the weights are the eigenvalues.** Take the axis of the state's own vector part:

$$
\vec u_{\vec s}=\frac{\vec s_\Psi}{\lvert\vec s_\Psi\rvert},\qquad
\tilde{Ϛ}_\Psi=\tfrac12\bigl(1+\lvert\vec s_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},++}(\vec u_{\vec s})
+\tfrac12\bigl(1-\lvert\vec s_\Psi\rvert\bigr)\tilde\Pi_{\mathrm{id},--}(\vec u_{\vec s}),
$$

so the coefficient of $\tilde\Pi_{\mathrm{id},++}$ is $\lambda_+$ and the coefficient of $\tilde\Pi_{\mathrm{id},--}$ is $\lambda_-$. The formula is the state's own spectral decomposition, and it is the whole of the state: one direction and two numbers.

**Each weight is one scalar part, so the eigenvalues are Born pairings with the state's own idempotents.** Because $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$,

$$
2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}(\vec u_{\vec s})\bigr)=\tfrac12\bigl(1+\lvert\vec s_\Psi\rvert\bigr)=\lambda_+,\qquad
2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},--}(\vec u_{\vec s})\bigr)=\tfrac12\bigl(1-\lvert\vec s_\Psi\rvert\bigr)=\lambda_- .
$$

**The reading is that the larger eigenvalue is the probability the state gives to its own axis.** The Born weight of the outcome along $\vec u$ is $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}(\vec u))$, so the spectrum of a state is the pair of weights it assigns to the two outcomes of the measurement along its own axis. The larger member exceeds one half by exactly half the radius, which is why the radius and the spectrum carry the same information.

**One consequence is that the state determines its idempotents, and the converse fails.** For $\lvert\vec s_\Psi\rvert\neq0$ the axis is the direction of the vector part and the pair $\{\tilde\Pi_{\mathrm{id},++}(\vec u),\tilde\Pi_{\mathrm{id},--}(\vec u)\}$ is fixed, because $\tilde\Pi_{\mathrm{id},--}(\vec u)=\tilde\Pi_{\mathrm{id},++}(-\vec u)$ names the same pair. So a mixed state sits on exactly one pair of idempotents, with both weights strictly between zero and one. The pure state is the case where one weight is one and the other is zero, and then the state is the idempotent itself.

**The general observable is the same construction with the normalisation released.** For $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ the identical argument gives $\lambda_\pm=h_t\pm\lvert\vec h_\Psi\rvert$ and $\tilde H_\Psi=\lambda_+\tilde\Pi_{\mathrm{id},++}(\vec u_{\vec h})+\lambda_-\tilde\Pi_{\mathrm{id},--}(\vec u_{\vec h})$. A state is that formula at $h_t=\tfrac12$ and $\lvert\vec h_\Psi\rvert=\tfrac12\lvert\vec s_\Psi\rvert$, so the state's spectrum is an observable's spectrum with the sum of the roots pinned to one.

### The Reading in the Older Coordinates

**The pair of idempotents cuts the algebra into four corners.** For $s,t\in\{1,2\}$ the **corner line** is $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$, and *Peirce Decompositions of the Biquaternion Algebra* proves the direct sum

$$
\mathbb{B}=\mathbb{B}_{11}\oplus\mathbb{B}_{12}\oplus\mathbb{B}_{21}\oplus\mathbb{B}_{22},
$$

four complex lines: the diagonal lines spanned by the idempotents, and the two mixed lines nilpotent, every element of $\mathbb{B}_{12}$ or of $\mathbb{B}_{21}$ squaring to zero.

**The corners are joint eigenspaces of the two multiplications, and that is a different spectrum.** Left multiplication by $\tilde\Pi_{\mathrm{id},++}$ is $+1$ on $\mathbb{B}_{11}\oplus\mathbb{B}_{12}$ and $0$ on the other two; right multiplication is $+1$ on $\mathbb{B}_{11}\oplus\mathbb{B}_{21}$ and $0$ on the other two. Those spectra are $\{1,0\}$ for every idempotent and every element. The state's two eigenvalues are not those: they are the weights the state puts on the two diagonal corners.

**The state lies wholly in its two diagonal corners.** On its own axis the mixed components vanish, because $\tilde{Ϛ}_\Psi$ and the two idempotents are all Hermitian:

$$
\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},--}=0,\qquad \tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}=0 .
$$

The state's corner decomposition is therefore $\tilde{Ϛ}_\Psi=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ with the two mixed terms absent, and the two eigenvalues are exactly the two diagonal coordinates.

**In any other axis the mixed terms are present, and they are nilpotents.** For a second axis $\vec u'$ with its pair $\tilde Q_{\mathrm{id}}'{}_{1,2}$, put

$$
\tilde n=\tilde Q_{\mathrm{id}}'{}_1\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}}'{}_2,\qquad
\tilde n^{\natural}=\tilde Q_{\mathrm{id}}'{}_2\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}}'{}_1,
$$

so that $\tilde n^{2}=0$ and

$$
\tilde{Ϛ}_\Psi=\tilde Q_{\mathrm{id}}'{}_1\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}}'{}_1+\tilde Q_{\mathrm{id}}'{}_2\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}}'{}_2+\tilde n+\tilde n^{\natural}.
$$

The two diagonal terms are the classical part of the state in that axis and the two mixed terms are the coherences. **The full dephasing channel of *Decoherence as Idempotent Projection* is exactly the deletion of $\tilde n+\tilde n^{\natural}$**, which is why that channel moves a state toward an axis rather than toward the centre, keeps the normalisation, and is a projection only at full strength.

**The purity sees the diagonal part and nothing else.** Cross terms vanish because $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, so

$$
2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi^{2}=\lambda_+^{2}+\lambda_-^{2}=\tfrac12\bigl(1+\lvert\vec s_\Psi\rvert^{2}\bigr).
$$

A nilpotent contributes nothing to the scalar part of a square, which is the algebraic reason a coherence leaves the purity untouched and shows up only in interference with a third element.

**The two limits are the two degenerate readings of one cut.** At $\lvert\vec s_\Psi\rvert=1$ one weight vanishes and $\tilde{Ϛ}_\Psi=\tilde\Pi_{\mathrm{id},++}(\vec u_{\vec s})$: the state is the idempotent, one corner carries all the weight, and the state is a zero divisor of the algebra. At $\lvert\vec s_\Psi\rvert=0$ the two weights meet at $\tfrac12$ and $\tilde{Ϛ}_\Psi=\tfrac12 e_t$ is central: the axis is not determined, hence neither are the two idempotents.

**A degenerate state is a diabolic point and never an exceptional one.** *Exceptional Points and the Nilpotent Regime in the Biquaternion Spectrum* proves that an exceptional point needs a complex, non-Hermitian vector part, and that no Hermitian element has one. So the degenerate state has no Jordan block: its centraliser is the whole algebra, every axis serves equally, and the two idempotents are free rather than missing.

**The failure of idempotency is central, and it is the product of the eigenvalues.** Subtracting the square from the element, with $a=\lambda_+$, $b=\lambda_-$, $1-a=b$ and $1-b=a$,

$$
\tilde{Ϛ}_\Psi-\tilde{Ϛ}_\Psi^{2}=a(1-a)\tilde\Pi_{\mathrm{id},1+b}(1-b)\tilde\Pi_{\mathrm{id},--}=ab\,e_t=N\,e_t .
$$

So the element's distance from being an idempotent is a multiple of the unit, the multiple is the product of its eigenvalues. **The defect from idempotency is central, and its size is the product of the roots.**

**The product of the eigenvalues is the reason for everything that follows.** $N$ is large exactly when the two eigenvalues are both far from zero, that is, when the state is far from pure. $N$ is zero exactly when one eigenvalue vanishes, that is, when the state is a rank-one idempotent.

**The same Vieta pair explains why the norm carries no factor while the normalisation carries two.** A sum of diagonal entries is twice the scalar part, because the image is two-dimensional; a product of eigenvalues is the norm itself, because no dimension count enters a product. The asymmetry is the point of the convention, and it is why the entropy formula below has no factor to dispose of.

### The Table

**The slice at four radii, recomputed.**

| $\lvert\vec s_\Psi\rvert$ | $\lambda_+$ | $\lambda_-$ | $N$ | $\mathcal H$ | $2\,\mathrm{Sc}$ | $S_{\mathrm{lin}}=2N$ | concurrence $2\sqrt N$ | $S_{\mathrm{vN}}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1$ (pure) | $1$ | $0$ | $0$ | $0.50$ | $1$ | $0$ | $0$ | $0$ |
| $0.8$ | $0.9$ | $0.1$ | $0.09$ | $0.41$ | $1$ | $0.18$ | $0.60$ | $0.469$ |
| $0.5$ | $0.75$ | $0.25$ | $0.1875$ | $0.3125$ | $1$ | $0.375$ | $0.866$ | $0.811$ |
| $0$ (maximally mixed) | $0.5$ | $0.5$ | $0.25$ | $0.25$ | $1$ | $0.5$ | $1$ | $1$ |

**Every entry is a closed form and every one checks.** The two spectra columns add to one and multiply to $N$; the $2N$ column is the linear entropy, the $2\sqrt N$ column the concurrence, and the last is the binary entropy at $\lambda_+$. The table is generated by one magnitude, and every column is a reading of it.

### The Four Readings

**The first reading is mixedness.** The linear entropy is a multiple of $N$:

$$
S_{\mathrm{lin}}=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi-\tilde{Ϛ}_\Psi^{2}\bigr)=\tfrac12\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=2N .
$$

The spectral entropy is a function of $N$ alone on the slice. With $\lambda_+=\tfrac12\bigl(1+\sqrt{1-4N}\bigr)$,

$$
S_{\mathrm{vN}}=h\bigl(\lambda_+\bigr)=h\!\left(\frac{1+\sqrt{1-4N}}{2}\right),
$$

where $h$ is the binary entropy. The square root is real because $N\le\tfrac14$ on the slice, and $\tfrac14$ is the value at the centre of the ball. **$N$ fixes the entropy.** The converse also holds on the slice, because the map is monotone and one-to-one.

**The second reading is entanglement.** For the reduced state of one copy of a pure pair, the concurrence is

$$
\mathcal{C}=2\sqrt{N(\tilde{Ϛ}_\Psi)} .
$$

A maximally entangled pair gives $N=\tfrac14$ and $\mathcal{C}=1$; a product state gives $N=0$ and $\mathcal{C}=0$. The mixedness of a half and the entanglement of the whole are one number.

**The third reading is the boundary.** $N=0$ is exactly the pure states, which are the idempotents, which are the zero divisors, which are the N-null elements of the sector. The condition is written as a norm condition, $\{\langle\tilde Q\rangle_{\natural}=0\}$, and that set is the zero-divisor cone. The pure states form a two-sphere. **The same surface is the light cone on the material side and the set of pure states on the informational one**, and no third object is needed to explain either.

**The fourth reading is thermal.** The Gibbs state of a Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=h_t e_t+i\vec h_\Psi$ is the state whose vector part is

$$
\vec s_\Psi=-\tanh\bigl(\beta\lvert\vec h_\Psi\rvert\bigr)\vec u_\Psi,\qquad \beta=\frac{1}{T},
$$

so

$$
N=\tfrac14\bigl(1-\tanh^{2}(\beta\lvert\vec h\rvert)\bigr)=\frac{1}{4\cosh^{2}(\beta\lvert\vec h\rvert)} .
$$

$N$ is then monotone in the temperature, decreasing from $\tfrac14$ at $T=\infty$ to $0$ at $T=0$. §*The Thermodynamic Reading* takes this path up in full: the two ends of it, Curie's law, and the third law. The vector is the magnetisation, of maximal length one; the low-temperature saturation is the approach to the boundary, which no finite temperature reaches; and the high-temperature expansion $\lvert\vec s_\Psi\rvert\approx\lvert\vec h_\Psi\rvert/T$ is Curie's law. **The three thermal statements — monotonicity in $T$, saturation, and Curie — are one formula read at three temperatures.**

**A fifth reading, in the corpus, is decoherence.** A state entangled with an environment and then traced over moves inward: the purity falls, $2N$ rises, $S(N)$ rises with it. The boundary is where the environment has learned nothing and the interior is where it has. The word *trace* here belongs to the partial trace of the environment's module, which is the carrier the convention asks for. The channel is unital, and §*The Ideal Boundary* states why that is the property the inward motion rests on: a non-unital channel can move a state the other way.

### The Direction

**High $N$ means low information.** The corpus is explicit: the quaternionic norm is *the impurity that the informational side reads as information*, and the entropy is *the information the state fails to hold*. $N$ is a deficit. Every sentence in this article must be read with that sign, and the table above is the arithmetic of it.

## The Picture

**The object to draw is a cone, and the ball of states is a slice of it.** The N-null set of the sector is $\{\langle\tilde Q\rangle_{\natural}=0\}$, which on $\mathbb{B}_{\Psi}$ is $h_t=\lvert\vec h_\Psi\rvert$. The positivity of a state is the same condition written with $\ge$, so the states are the interior of that cone and the pure states are its surface. The plane $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ cuts the cone, and the cut is the ball $\lvert\vec s_\Psi\rvert\le1$. So the sphere a reader draws is the sector's N-null cone read in section, and the interior of the ball is the interior of the cone.

**On that reading $N$ is a distance from the surface.** On the slice

$$
4N=1-\lvert\vec s_\Psi\rvert^{2},
$$

so $N$ depends on the radius alone, it is largest at the centre, and it vanishes on the surface. The interior of the ball is the region $N>0$, and the impurity grows as the point leaves the boundary.

### The Radius Is a Speed

**The coordinate that fills the ball is a speed, and the corpus fixes that reading.** The radius is a hyperbolic tangent, $r=\lvert\vec s_\Psi\rvert=\tanh\rho$, the centre is the rest frame, the boundary is the unit speed, and a boost is a hyperbolic translation. Then

$$
\gamma=\cosh\rho=\frac{1}{\sqrt{1-\lvert\vec s_\Psi\rvert^{2}}},\qquad
N=\frac{1}{4\gamma^{2}},\qquad
S_{\mathrm{lin}}=\frac{1}{2\gamma^{2}} .
$$

**Read: the impurity is the inverse square of the time-dilation factor.** A pure state is the lightlike limit, $\gamma\to\infty$ and $N\to0$. The maximally mixed state is the rest frame, $\gamma=1$ and $N=\tfrac14$. A mixed state is a boosted state, and its linear entropy $\tfrac12\gamma^{-2}$ is half the inverse square of its $\gamma$.

**The thermal formula of §*The State Slice* is this formula.** The Gibbs vector $\vec s_\Psi=-\tanh(\beta\lvert\vec h_\Psi\rvert)\vec u_\Psi$ is the same line at $\rho=\beta\lvert\vec h_\Psi\rvert$. The temperature and the speed are two physical inputs to one number on the ball.

### What One Measurement Returns

**A single measurement returns a coin, and the coin is a projection of the point.** For a unit axis $\vec u$,

$$
p(\vec u)=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}(\vec u)\bigr)=\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr).
$$

The first equality is the Born weight of *States, Observables and the Born Weight*. The second is its value on the slice, at $h_t=\tfrac12$ and $\vec h_\Psi=\tfrac12\vec u$.

**The probabilities are not an obstacle to the picture. They are the only image of it.** One run gives one bit. Three orthogonal axes with counted frequencies give the vector,

$$
\vec s_\Psi=\sum_{i=1}^{3}\bigl(2p(\vec u_i)-1\bigr)\vec u_i ,
$$

and no measurement and no set of measurements returns anything else.

**The radius is the best bias the state allows, and that is the operational content of the word impurity.** Because $\vec s_\Psi\cdot\vec u\le\lvert\vec s_\Psi\rvert$, with equality on the state's own axis,

$$
\lvert\vec s_\Psi\rvert=\max_{\vec u}\bigl(2p(\vec u)-1\bigr)=b_{\max},\qquad
S_{\mathrm{lin}}=\tfrac12\bigl(1-b_{\max}^{2}\bigr).
$$

A pure state predicts its own axis with certainty, $b_{\max}=1$. The maximally mixed state predicts nothing better than a fair coin, $b_{\max}=0$. The entropy is a monotone function of the best prediction available, and no axis beats the own axis.

**The point itself is never observed.** The vector is a summary of three biases, and the statement that the summary is a point of the ball is the statement that the three biases are consistent with one length. The ball is the set of bias triples a state can produce, and nothing in it is hidden.

### The Two Drawings

**The flat ball is the Klein model, and it is honest about the boundary and dishonest about the angles.** With $r=\tanh\rho$ the Euclidean radius is the hyperbolic tangent of the rapidity, chords are geodesics, and the sphere $\lvert\vec s_\Psi\rvert=1$ is the set of points at infinity. Distances read off the flat drawing are therefore wrong away from the centre, and that is one reason the picture is hard to hold.

**The faithful drawing is a hemisphere of radius $\tfrac12$.** Its pole is the maximally mixed state, its equator is the pure sphere, its latitude is the purity, and the distance from the pole to the equator is the finite number $\pi/4$. The factor $\tfrac14$ of the whole subject is the squared radius of that hemisphere, as *The Fubini–Study Geometry and the Biquaternion Norm* records. Nothing diverges at the boundary in that picture. What diverges is the Bloch coordinate, through the Jacobian of $r=\sin\theta$.

| the drawing | what it shows | what it distorts |
| --- | --- | --- |
| the flat ball, $\lvert\vec s_\Psi\rvert\le1$ | the boundary, the incidence of points, the axis and the radius | the angles and the distances: chords are geodesics, and the boundary lies at infinity |
| the hemisphere of radius $\tfrac12$ | the purity as latitude, the finite distance $\pi/4$, the round metric | the cone, which no single slice shows |

**Neither drawing shows the cone.** Both are pictures of one slice. The cone needs the scalar coordinate as well, and in that four-space the sign of $N$ alone says on which side of the surface an element lies.

### The Frame Moves the Picture

**The radius is frame-dependent and the norm of the element is not.** A boost is a congruence by an element of norm one. It fixes $N(\tilde{Ϛ}_\Psi)$ and it moves $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi$, so after renormalisation the radius moves by velocity addition:

$$
r'=\frac{r+\tanh\theta}{1+r\tanh\theta}.
$$

The picture belongs to the frame: *how mixed* is a verdict on the slice, exactly as *how fast* is.

**The material column of §*The Duality* says the same thing with the names exchanged.** A particle has a definite mass and a frame-dependent energy; a state has a definite norm and a frame-dependent purity. The invariant sits on the element, and the running number sits on the slice.

**The strongest objection is that the picture adds a dimension nobody measures.** It does not. The extra coordinate is the scalar part, the normalisation fixes it, and the measured numbers remain the three biases of §*What One Measurement Returns*. The cone and the hemisphere are two readings of one set of data, one algebraic and one metric, and neither adds an observable.

**What the picture owes to the algebra, and what to the dictionary.** The cone, the slice, the sphere as the null boundary, the linear law $p(\vec u)=\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr)$, the reconstruction from three axes and the maximal-bias identity are forced. The words *speed*, *magnetisation*, *Klein model* and *hemisphere* are readings, and §*What Is Forced and What Is Dictionary* lists them as such.

**Checked, on one hundred draws each.** The Born weight $\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr)$ against the pairing, worst error $1.1\times10^{-16}$; no axis beating the own-axis bias, excess $0$; the reconstruction from three orthogonal axes, worst error $6.1\times10^{-16}$; $N=1/(4\gamma^{2})$ and $S_{\mathrm{lin}}=1/(2\gamma^{2})$, worst errors $1.1\times10^{-16}$ and $3.0\times10^{-16}$; the radius law under a boost, worst error $3.3\times10^{-16}$, with $N$ of the element fixed to $7.8\times10^{-15}$; and the pole-to-equator distance $\pi/4$, exact.

### The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics

**The congruence is literally a Lorentz transformation of the informational element, written with the coordinate list $(2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi,\ \vec s_\Psi)$ attached to it.** With $c=\cosh\theta$ and $s=\sinh\theta$, a boost along the unit axis $\vec u$ acts by

$$
2\,\mathrm{Sc}\mapsto c\,(2\,\mathrm{Sc})+s\,(\vec s_\Psi\cdot\vec u),\qquad
\vec s_\Psi\cdot\vec u\mapsto s\,(2\,\mathrm{Sc})+c\,(\vec s_\Psi\cdot\vec u),\qquad
\vec s_{\Psi\perp}\mapsto\vec s_{\Psi\perp} ,
$$

which is the boost of the material sector with the momentum replaced by the state's own informational element. Verified to $8.9\times10^{-16}$ on a hundred draws. So the reversible group of the informational sector is the Lorentz group, and it is one group on both sides — which is not surprising, since there is one norm.

**What differs is the space it acts on, and that is the whole of the qualification.** On $\mathbb{B}_{\Phi}$ it acts on material-sector elements by linear maps. On $\mathbb{B}_{\Psi}$ it acts on the ball by projective maps, and there it is the isometry group of hyperbolic three-space in the Klein model: hyperbolic distances are preserved to $1.4\times10^{-15}$. The ball is not spacetime, and a congruence is not a motion of a state through spacetime.

**Two readings that follow from the misreading must be refused.**

**The first is that the hemisphere carries the rapidity.** It does not. A boost is not an isometry of the Bures angle — changed by up to $0.46$ rad in a sample — because the Bures metric is invariant under the unitary subgroup and a boost is Hermitian and not unitary. Latitude on the hemisphere is the purity, as §*The Two Drawings* says; it is not the rapidity. The rapidity is a coordinate of the flat ball.

**The second is that a boost purifies.** It does not, and it cannot. The congruence fixes $N(\tilde{Ϛ}_\Psi)$ while it moves the doubled scalar part, so what changes is the normalisation and not the invariant. The entropy read on the slice does move — the centre reads $0.693$ nats before a boost of rapidity one and $0.365$ after — and that movement is a change of frame, exactly as the corresponding energy is. An invariant entropy would have to be a function of $N$ alone, and a function of $N$ alone needs the slice; the algebra has no scale (obstruction O20) and supplies no second invariant.

**The orbit is a hypercycle and not a chord.** A boost translates along its axis, so a state on the axis moves along a geodesic of the ball, while a state off the axis moves along a curve at constant hyperbolic distance from it. In the case drawn the off-axis orbit departs from the chord by $0.115$. The flat ball draws the geodesics straight and the motions curved, which is the reverse of what the eye expects.

**The group is not closed under composition on either side, and the failure is the Wigner rotation.** The Hermitian elements of norm one are the boosts, and they are not closed under multiplication. Two boosts along axes $\vec u_1,\vec u_2$ with rapidities $\theta_1,\theta_2$ and angle $\theta_{\mathrm{phs}}$ between the axes compose to

$$
U=L\,R,\qquad R \text{ a rotation about } \pm\,\vec u_1\times\vec u_2,\qquad
\tan\tfrac{\Omega}{2}=\frac{\sinh\tfrac{\theta_1}{2}\sinh\tfrac{\theta_2}{2}\sin\theta_{\mathrm{phs}}}
{\cosh\tfrac{\theta_1}{2}\cosh\tfrac{\theta_2}{2}+\sinh\tfrac{\theta_1}{2}\sinh\tfrac{\theta_2}{2}\cos\theta_{\mathrm{phs}}},
$$

with $L$ Hermitian of norm one. Verified: the axis is $\pm\vec u_1\times\vec u_2$ to $6.5\times10^{-15}$, and the closed form to $1.0\times10^{-15}$ over two hundred draws. For $\theta_1=\theta_2=1$ and $\theta_{\mathrm{phs}}=\pi/2$ the angle is $0.4208$ rad. The corpus has this on the material side in *The Wigner Rotation and the Information Content of a Boost*.

**The angle depends on the frame change and not on the state, and that is what makes it a statement about the frame.** The same closed form applies in the ball because it is a fact about $\mathbb{B}$ and not about what $\mathbb{B}$ acts on. It is therefore one theorem with two readings, and no new content arises from the informational side beyond the reading.

**Of the two factors, only $R$ is an isometry of the Bures angle.** $R$ is unitary, so it leaves every Bures distance fixed, to $5.8\times10^{-16}$; $L$ is Hermitian, and it changes them by up to $0.734$ rad in a sample. The Wigner rotation is thus exactly the part of a frame change that the Bures geometry cannot see, while the Klein geometry sees both factors. A geometry that carries a latitude cannot also carry the orientation.

**Its content is relational, and for a single state it is not observable.** A rotation can be absorbed into the choice of measurement axes, so nothing about one state distinguishes a frame change that includes $R$ from one that does not. What the rotation moves is the orientation of the state relative to the frame that the boost axes define — and, between two states, the relative orientation, which a boost distorts by up to $2.83$ rad in a sample while $R$ preserves it. The Wigner rotation is a fact about a *comparison*, in the ball as in the laboratory.

**One caution on the name.** The Wigner rotation is the kinematic effect of composing two boosts; Thomas precession is its rate along an accelerated path. They are the same holonomy read once and read differentially, and the second is a reading of the first, not a separate result. In the literature of Einstein velocity addition the same structure is a gyrogroup and the angle is its gyration, which is where the material-sector statement already lives.

**The four points that settle the reading, and what each settles.**

| the point | the statement | what it settles |
| --- | --- | --- |
| the closed form | $\tan\tfrac{\Omega}{2}$ in the two rapidities and the angle between the axes, to $1.0\times10^{-15}$ | the angle is computable, and the same number serves both sectors |
| the polar split | $R$ unitary and Bures-isometric; $L$ Hermitian and Bures-distorting | the hemisphere cannot carry orientation, and latitude and orientation cannot share one drawing |
| relational observability | a single state cannot register $R$; only a comparison can | the Wigner angle is a fact about frames, not about states |
| the naming | Wigner rotation is the finite holonomy, Thomas precession its differential | one result, two readings, and no double counting |

**The summary is one sentence.** The Lorentz group is pertinent to both sectors because the norm is one object; it acts on Minkowski space in one and on hyperbolic space in the other; and no identification of information with velocity follows from the sharing.

## The Ideal Boundary

**In both sectors the cone is the ideal case.** *Ideal* here means the limiting class, and the word has a second, algebraic meaning that must be refused: the N-null set is not an ideal of the ring, and the difference is one line. This section states the limiting sense, refuses the algebraic one, and gives the one algebra that makes the boundary unreachable from the inside.

**The N-null set absorbs multiplication on both sides.** Because $N(AB)=N(A)N(B)$, an element with $N(A)=0$ stays null under multiplication by anything:

$$
N(AB)=N(A)N(B)=0,\qquad N(BA)=N(B)N(A)=0 .
$$

That is absorption, and it is exact.

**It is not closed under addition, and the article's own pair of idempotents shows it.** For every unit $\vec u$,

$$
\tilde\Pi_{\mathrm{id},++}(\vec u)+\tilde\Pi_{\mathrm{id},--}(\vec u)=e_t,\qquad N\bigl(\tilde\Pi_{\mathrm{id},++}(\vec u)\bigr)=0,\qquad N(e_t)=1 .
,\qquad 
\tilde\Pi_{\mathrm{id},++}(\vec u)+\tilde\Pi_{\mathrm{id},--}(\vec u)=e_t,\qquad N\bigl(\tilde\Pi_{\mathrm{id},--}(\vec u)\bigr)=0,\qquad N(e_t)=1 .
$$

The sum of two N-null elements is the unit. A set closed under multiplication by any element and not closed under addition is an absorbing multiplicative semigroup, and not an ideal. A sentence that calls the cone an ideal in the ring sense is false. A sentence that calls it an ideal in the limiting sense is the subject of this section.

### The Sign Does Not Cross

**No invertible congruence carries an element across the cone.** For $U$ with $N(U)\neq0$,

$$
N\bigl(U\tilde QU^{*}\bigr)=N(U)N(\tilde Q)N(U^{*})=\lvert N(U)\rvert^{2}N(\tilde Q),
$$

because $N(\tilde Q^{*})=\overline{N(\tilde Q)}$. The multiplier is a non-negative real, so the sign of $N$ is a congruence invariant and each cone maps onto itself. With $N(U)=1$ the multiplier is one, and that is the invariance of §*Why $N$ Is the Ledger Entry*.

**This is the sharp content of the word *unreachable*.** The boundary is not a limit of the interior under the reversible motions of the sector. It is a separate class, entered only by an element whose invariant is zero.

### The Material Side: $m=0$ Is the Entry Fee

**A massive element has a fixed negative norm, and no boost moves it.** On shell $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^{2}$. With $E=\gamma m$ and $\vec p=\gamma m\vec v$ the two terms cancel identically,

$$
-E^{2}+\lvert\vec p\rvert^{2}
=-\gamma^{2}m^{2}\Bigl(1-v^{2}\Bigr)
=-m^{2},
$$

for every $\gamma$. The class is fixed by $m$ and by nothing the frame does.

**The boundary is not approached. It is entered.** $E=\gamma m$ diverges as $v\to 1$, so a massive element would need unbounded energy to arrive, and it never does. The element on the cone is the one with $m=0$, and there $\gamma$ is undefined: the photon is on the boundary for every momentum, and no massive particle is near it at any energy.

### The Informational Side: One Cone, One Fee

**The pure states are the boundary, and they are populated too.** They are the idempotents, they are exact elements of the algebra, and they form a two-sphere. So on this side the boundary is a class and not a limit, exactly as on the material side.

**The interior cannot reach it by a boost.** With $r=\lvert\vec s_\Psi\rvert$ and $t=\tanh\theta$,

$$
r'=\frac{r+t}{1+rt},\qquad 1-r'=\frac{(1-r)(1-t)}{1+rt}>0 .
$$

Every finite boost leaves the state strictly inside, and the identity that makes velocity addition also makes the boundary unreachable. The cost of reaching purity is infinite rapidity.

**The thermal route costs the same infinity.** $N=1/\bigl(4\cosh^{2}\beta\lvert\vec h_\Psi\rvert\bigr)$ is positive at every finite $\beta$ and vanishes only as $\beta\to\infty$, which is $T=0$. On this sector the third law and the unreachability of the cone are one formula.

### What the Reading Adds, and What It Costs

**The physical version is a statement about resources, and it is not algebra.** *No preparation reaches exact purity* is a claim about isolation. The algebra does not make it, and cannot: the idempotents are in the algebra, and a prepared state is a state. What the algebra makes is the weaker and sufficient statement — the interior has no reversible path to the boundary.

**The strongest objection is that decoherence is not a one-way pump, and it is right.** Spontaneous emission is non-unital: it drives a state toward its ground state, which is pure, so it can raise the purity. *Decoherence pushes every state inward* is therefore false as stated. What is true is narrower. A unital channel cannot raise the purity, and the depolarising model shows the direction,

$$
\tilde{Ϛ}_\Psi\longmapsto(1-p)\tilde{Ϛ}_\Psi+p\,\tfrac12 e_t,\qquad r\longmapsto(1-p)r ,
$$

which moves the state inward at every $p>0$ and freezes it at $p=0$. So the inward motion is a property of the unital coupling — the dephasing channel of §*The State Slice*, the partial trace over an environment joined by a unitary on the whole — and not of the word *decoherence*.

**The honest form is therefore three sentences and not one.** The boundary exists and is exact. No reversible motion of the sector crosses it. Every unital coupling moves a state away from it. The laboratory claim needs one premise more, that every real coupling is unital, and the algebra does not supply that premise.

### A Skeleton for a Later Article

**The parallel deserves an article of its own, and this section leaves only its skeleton.** One cone, one sign, and two populations of the boundary: massless elements and pure states. Three questions such an article would have to settle.

**The first is which couplings are unital**, and whether an environment's coupling is one of them. The corpus gives the dephasing channel and the partial trace; it does not classify the channels.

**The second is whether the material side has a primitive that plays the role of a channel**, driving an element off the cone as a channel drives a state off the boundary. Nothing in this article answers it.

**The third is whether the two entry fees are one quantity read twice.** Mass on the material side and rapidity on the informational side both measure the distance from the boundary, and both cost an infinity to remove. Whether they are the same number in different letters is a question of the programme, not of this audit.

**Checked, on one hundred draws each.** Multiplicative absorption, worst error $3.2\times10^{-15}$; the congruence identity with multiplier $\lvert N(U)\rvert^{2}$, worst error $5.5\times10^{-15}$ and no sign crossing; $N(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})=1$ against $N(\tilde\Pi_{\mathrm{id},++})=0,\quad N(\tilde\Pi_{\mathrm{id},--})=0$; the on-shell invariant at every rapidity, worst error $9.1\times10^{-13}$; and the identity $1-r'=(1-r)(1-t)/(1+rt)$ to $2.0\times10^{-16}$. The depolarising radius law $r\mapsto(1-p)r$, worst error $1.1\times10^{-16}$; the dephasing channel never increasing the radius, worst increase $0$; and amplitude damping raising it by up to $1.13$, which is the objection of §*What the Reading Adds* in numbers. Above rapidity about nineteen, floating point rounds $\tanh\theta$ to one and a numerical test reports the boundary as reached; the identity is the warrant, not the sample.

## The Thermodynamic Reading

**Temperature is a coordinate on the ball, so the reading is available from the start and is not an extra layer.** The Gibbs state is a temperature-parametrised curve from the centre to the boundary, and the corpus develops it in *Quantum Thermodynamics in Biquaternionic Form*. This section records what the curve says about $N$ itself, since that is the object of this article: the two ends of the path are the two values of the norm, and the third law of thermodynamics is the unreachability of §*The Ideal Boundary* in thermal vocabulary.

### The Path

**The closed form is forced once the Gibbs dictionary is granted.** Take $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_\Psi$ and write $x=\beta\lvert\vec h_\Psi\rvert$. The matrix image has eigenvalues $h_t\pm\lvert\vec h_\Psi\rvert$, so

$$
\tilde{Ϛ}_{\Psi,\beta}=\frac{e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}}{\mathrm{tr}\,e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}}
=\tfrac12\bigl(e_t-i\tanh x\,\vec u_\Psi\bigr),\qquad
\mathrm{tr}\,e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}=2e^{-\beta h_t}\cosh x .
$$

**The scalar part of the Hamiltonian drops out of the state.** $h_t$ enters the trace and cancels in $\tilde{Ϛ}_{\Psi,\beta}$: an offset in energy is invisible to the state, and therefore to the impurity. Two Hamiltonians that differ by a central term have the same Gibbs path.

**The path is a boost orbit, renormalised, and that is the exact form of the claim that temperature is a rapidity.** Apply a boost of rapidity $\theta$ to the centre and renormalise. The image has $2\,\mathrm{Sc}=\cosh\theta$ and radius $\tanh\theta$, so after division by its own doubled scalar part,

$$
r=\tanh\theta,\qquad N=\frac{1}{4\cosh^{2}\theta},
$$

which is the Gibbs formula under the identification $\theta=\beta\lvert\vec h_\Psi\rvert$. Verified to $2.2\times10^{-16}$ over fifty draws. So the whole thermal family with a fixed Hamiltonian is one orbit of the congruence group, read after renormalisation.

**Rapidities add and radii compose, which is the velocity-addition law already in the article.** Two successions of heating at fixed axis give $r_{12}=(r_1+r_2)/(1+r_1r_2)=\tanh(\theta_1+\theta_2)$, to $2.2\times10^{-16}$. The composition is therefore associative in $\theta$ and not in $r$, and the bound $r<1$ is preserved for the same reason it is preserved for velocities.

**This does not contradict §*Remarks* on the path not being an orbit.** The orbit is of the centre, and the map that carries it onto the slice is a division by $2\,\mathrm{Sc}$ — not a congruence. The unrenormalised orbit keeps $N=\tfrac14$; the renormalised one loses it. The distinction is exactly the one §*Fixed and Running* draws, and it is the reason the thermodynamic family is a family of frames rather than a family of states.

**On the slice the norm reads the same formula as one number:**

$$
N=\frac{1}{4\cosh^{2}x},\qquad S_{\mathrm{lin}}=\frac{1}{2\cosh^{2}x},\qquad
\lambda_\pm=\tfrac12\bigl(1\pm\tanh x\bigr).
$$

### The Two Ends

| | $T\to\infty$, $x\to0$ | $T\to0$, $x\to\infty$ |
| --- | --- | --- |
| radius $\lvert\vec s_\Psi\rvert=\tanh x$ | $0$ | $1$ |
| $N$ | $\tfrac14$ | $0$ |
| $\lambda_\pm$ | $\tfrac12,\tfrac12$ | $1,0$ |
| $S_{\mathrm{lin}}=2N$ | $\tfrac12$ | $0$ |
| $S_{\mathrm{vN}}$ | $\ln 2$, one bit | $0$ |
| position | the centre | the boundary |
| reading | maximum disorder, no information | pure ground state, full information |

**The left column is the centre and the right column is the cone.** The two values of the norm are the two ends of one path, and the thermodynamic words name them without adding a parameter.

### Curie's Law

**The high-temperature end is Curie's law, and the expansion is the whole of it.** For $x\ll1$, $\tanh x=x-x^{3}/3+\dots$, so

$$
\lvert\vec s_\Psi\rvert\approx\beta\lvert\vec h_\Psi\rvert=\frac{\lvert\vec h_\Psi\rvert}{T},
$$

with relative error $x^{2}/3$. The magnetisation falls as the inverse temperature, and the coefficient is the magnitude of the Hamiltonian's vector part. No further input enters, so the law is the linear term of a hyperbolic tangent.

### The Third Law

**The right-hand end is approached exponentially and never reached.** With $S_{\mathrm{vN}}$ in nats,

$$
S_{\mathrm{vN}}=\log 2+\log\cosh x-x\tanh x\;\sim\;2x\,e^{-2x},
$$

so the entropy and every derivative of it vanish at $T=0$: the state arrives at the boundary flat to all orders. The specific heat $C=x^{2}\mathrm{sech}^{2}x$ vanishes at both ends, with the Schottky maximum $0.439$ at $x=1.1997$ — the corpus article's numbers, quoted and not recomputed here.

**Read with §*The Ideal Boundary*, cooling is a motion toward the boundary that stops strictly short of it.** Purity and absolute zero are one limit, and the reason no preparation reaches the one is the reason no boost reaches the unit speed.

### What the Reading Costs

**The third law is reproduced, not explained.** In a finite-dimensional model with a nondegenerate ground state, $S\to0$ is a theorem of the Gibbs formula. The physical third law says more than that, and this reading does not supply the more.

**The strongest objection is a degenerate Hamiltonian, and it is a real obstruction.** If $\lvert\vec h_\Psi\rvert=0$ the Hamiltonian is central, the Gibbs state is $\tfrac12e_t$ at every temperature, and $N=\tfrac14$ for all $\beta$: the path is a single point at the centre, and cooling purifies nothing. The reading therefore needs a gap, $\lvert\vec h_\Psi\rvert\neq0$, exactly as the material reading needs $m\neq0$ for the interval to be a coordinate. A degenerate ground space gives residual entropy in place of a pure state.

**A second limit of the reading is the sign of $\beta$.** The corpus restricts the physical domain to $\mathrm{Re}\,\beta>0$. A formal $\beta<0$ reflects the vector through the centre, $\vec s_\Psi\mapsto-\vec s_\Psi$, with $N$ unchanged, so the ball is traversed on the positive-temperature side only and the reflection is not admitted. Population inversion lies outside the reading.

**A third is that the path is one-parameter and static.** It says where the state sits at equilibrium; it does not say how the state arrives, and that question belongs to the channels of §*The Ideal Boundary*.

### Toward the Articles

**The corpus owns the thermodynamic reading; this section is its $N$-side digest, and a dedicated article would take up three questions.** §*Remarks: What the Reading Cannot Supply* lists the four limitations of the reading itself; the questions below are about the boundary, and are separate. The first is whether the two populations of the boundary — $m=0$ and the idempotents — are one object or two, given that they are the same cone. The second is whether $\beta$ has a meaning in the material sector beyond the imaginary-time displacement the corpus records. The third is whether the degeneracy obstruction of this section is the same statement as the vanishing of a mass gap.

**Checked, on one hundred draws each.** The Gibbs state built from the matrix exponential against the closed form, worst error $5.3\times10^{-16}$; $2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi,\beta}=1$ to $2.2\times10^{-16}$; $N=1/(4\cosh^{2}x)$ to $1.4\times10^{-16}$; the trace $2e^{-\beta h_t}\cosh x$ to $5.5\times10^{-12}$; $E=h_t-\lvert\vec h_\Psi\rvert\tanh x$ to $8.9\times10^{-16}$; $S_{\mathrm{vN}}$ against the binary entropy to $7.6\times10^{-16}$, with the asymptotic form $2xe^{-2x}$ holding to five per cent at $x=10$; the Schottky maximum at $x=1.19968$ with $C_{\max}=0.439229$, the root of $x\tanh x=1$; the Curie relative error against $x^{2}/3$ at four values of $x$; and a central Hamiltonian giving $N=\tfrac14$ at every $\beta$ to $5.6\times10^{-17}$.

## Remarks: What the Reading Cannot Supply

**Four limitations are commonly pressed against the thermodynamic reading, and three of them are already certified elsewhere in the corpus.** This section places each in its article, narrows it to what the corpus does not say, and records one statement the algebra does supply: the thermal path cannot be an orbit of the reversible group. None of the four bears on the forced list of §*What Is Forced and What Is Dictionary*, because all four concern dynamics and couplings, which this article never claimed.

### The First: No Generator for the Path

**The algebra gives the form of reversible evolution and not its generator, and the corpus states this as an obstruction.** Every derivation of $\mathbb{B}$ is inner, so no element is a distinguished time translation: obstruction O18 of *What the Biquaternion Algebra Cannot Do*. A reversible motion is a congruence $\tilde{Ϛ}_\Psi\mapsto U\tilde{Ϛ}_\Psi U^{*}$ with $\lvert N(U)\rvert=1$, and the algebraic contribution is that the motion preserves $N$.

**That is exactly why the Gibbs path is not an orbit.** Along the path $N=1/(4\cosh^{2}x)$ runs from $\tfrac14$ to $0$ — the values $0.250$, $0.197$, $0.105$, $0.018$ at $x=0.01,\,0.5,\,1,\,2$ — while every reversible motion holds $N$ fixed, to $2.2\times10^{-16}$ over a hundred draws. The path crosses level sets of the norm, so no congruence generates it, and thermalisation is necessarily non-invertible.

**The gap the objection names is real, and its shape is sharper than *no equation of motion*.** The equation of motion exists and is excluded: no reversible equation of motion can carry a state along the thermal path. A generator for that path has to be a semigroup of the Lindblad type, which the corpus builds in *Quantum Channels and the Reversible–Irreversible Dichotomy* and does not derive.

### The Second: No Principle Choosing the Channel

**The corpus supplies the form of the channel and not the selection of it.** The dichotomy, the Kraus decomposition and the GKSL generator are in the channels article; what no article supplies is a principle that picks one channel for a given environment. The unitality premise of §*The Ideal Boundary* is the whole of the gap, and it is a premise about the world.

**Unitality has an exact algebraic reading, and it locates the premise precisely.** A channel is unital exactly when it fixes the centre $\tfrac12e_t$, the unique state of maximal $N$. Depolarising fixes the centre to $0$; amplitude damping moves it, from $N=\tfrac14$ to $0.1875$ at damping $g=\tfrac12$. So the premise says the coupling privileges no state, and real environments do privilege one — a ground state.

**One bound survives every channel.** None takes a state above $N=\tfrac14$, since $\tfrac14$ is attained only at the centre; the maximum over two hundred damped states was $0.2489$. The centre is stationary under the unital channels and a ceiling under all of them, so the impurity is bounded on the whole state space and not only on the slice.

### The Third: The Third Law Is Reproduced

**The corpus reproduces the endpoint statement and does not derive it**, as §*The Third Law* concedes. For a finite-dimensional model with a nondegenerate ground state, $S\to0$ is a theorem of the Gibbs formula, and the corpus's entropy articles — *Von Neumann Entropy and the Biquaternion Norm*, *Coarse-Graining and the Biquaternion Entropy Functional* — take that formula as given.

**Two of the three standard formulations are untouched.** The Nernst statement, that entropy differences vanish at $T=0$, is not addressed anywhere in the corpus. The unattainability statement, that finitely many finite operations cannot reach $T=0$, has the same shape as $1-r'=(1-r)(1-t)/(1+rt)$, and the coincidence is a reading.

**The one place the algebra adds rather than reproduces is that coincidence.** If unattainability is the unreachability of the boundary under reversible motion, the identity of §*The Ideal Boundary* is a proof of it. The identification is the programme's, and it is recorded here as such.

### The Fourth: The Level Ceiling

**The two-level restriction is not an open gap but a proved ceiling, and the corpus proves it.** Every finite-dimensional module of $\mathbb{B}$ is a direct sum of copies of the two-dimensional one, so a three-dimensional unital module does not exist: *The Qutrit Problem: Three-Level Systems Outside the Biquaternion Algebra*, with the level count, the nilpotency ceiling and the idempotent ceiling as the three obstructions.

**What is available follows from that theorem.** Every even level count is a direct sum of copies; odd counts arise only through the decompositions of tensor powers, the qutrit being the symmetric square of two fundamentals, $4=3\oplus1$; and infinite dimension is not excluded, since a countable direct sum of copies is a module, which is how the Fock-space articles are built. The ceiling is the algebra, four-dimensional over $\mathbb{C}$, not the module.

**So the objection is misdirected in its stated form, and the true version of it is open.** The unfinished question is not whether the algebra can carry many levels, because it can, but whether the composite route is the physically right one: a qutrit assembled as a symmetric square carries the superselection rule of that decomposition, which a fundamental three-level system would not.

### What the Remarks Do Not Touch

**Nothing in them bears on the forced list.** Multiplicativity, the eigenvalue product, the entropy as a function of $N$, the sign reversal, the Born law, the maximal-bias identity, absorption, the failure of additivity and the non-orbit character of the thermal path are properties of the algebra and of one slice; they hold whether or not a generator, a channel or a gap is ever supplied.

**The residue of the section is one statement, and it is forced.** The thermal path is not an orbit of the congruence group, because a congruence preserves $N$ and the path does not. That is why the thermodynamics here is a thermodynamics of states and not of motions, and it is the sharpest thing the algebra says about the objection.

**Checked.** $N$ along the Gibbs path at four values of $x$; the congruence invariance of $N$ over a hundred draws with $\lvert N(U)\rvert=1$, worst error $2.2\times10^{-16}$; the centre fixed by depolarising to $0$ and moved by amplitude damping to $N=0.1875$; the ceiling $N\le\tfrac14$ over two hundred damped states, largest $0.2489$; and the degenerate Hamiltonian at four temperatures to $10^{-12}$.

## Why $N$ Is the Ledger Entry

**The structural fact is multiplicativity.** For two elements,

$$
\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural},
$$

which is the property the norm has before any representation is chosen, and the property that $2\,\mathrm{Sc}$ does not have. Two hundred random biquaternions: zero failures, worst error $7.1\times10^{-14}$. **The information of a composite is the product of the norms of its parts**, exactly as the mass of a total four-momentum is the norm of the sum and not the sum of the masses.

**One bridge to the matrix model, named as a bridge.** The $2\times2$ image is

$$
\mathsf M_2(\tilde Q)=Q_tI_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr),
$$

and the determinant of that array is the norm at exponent $1$, $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$. A determinant is the multiplicative norm of the algebra and the matrix determinant is its standard carrier, the exponent the multiplicity of the carrier: $1$ on the $2\times2$ image and $2$ on the regular representation. Here it is the reason multiplicativity is forced, because the determinant of a product of arrays is the product of the determinants. Two hundred random draws: zero failures, worst error $2.0\times10^{-15}$.

**Invariance under every reversible motion follows from the same property.** For $U$ with $U^{*}U=e_t$, so that $N(U)N(U^{*})=1$,

$$
N\bigl(U\tilde QU^{*}\bigr)=N(U)N(\tilde Q)N(U^{*})=N(\tilde Q).
$$

One hundred random draws, zero failures, worst error $7.7\times10^{-13}$. $N$ survives every $*$-unitary congruence. The material statement of the same fact is that $N$ survives every congruence by an element of norm one, and the group of those elements is the Lorentz group read as the norm automorphisms of the sector.

**The doubled scalar part has none of this.** A sum of squares is not multiplicative:

$$
\mathcal H(AB)\neq\mathcal H(A)\mathcal H(B).
$$

Two hundred of two hundred random pairs fail. In one draw $\mathcal H(A)=9.79$ and $\mathcal H(B)=19.98$, so the product of the norms is $195.6$, while the norm of the product is $9.47$. **That is why the conservation law is written with $N$ and not with the sum of squares**, and why the entropy — a function of $N$ — is the quantity a composite carries and a reversible motion preserves.

**One object, two properties.** $N$ multiplies under composition and it is invariant under the reversible motions of its sector. Nothing further is needed to make it a ledger entry, and no count of diagonal entries is involved anywhere.

## The Duality

**One pair of operations, with the roles exchanged.**

| | material sector, $\mathbb{B}_{\Phi}$ | informational sector, $\mathbb{B}_{\Psi}$ |
| --- | --- | --- |
| the element | four-momentum $\tilde P_\Phi$ | state $\tilde{Ϛ}_\Psi$ |
| $2\,\mathrm{Sc}$ | $2iE$, free (the frame) | $1$, fixed (normalisation) |
| the norm $N$ | $-m^{2}$, fixed | $\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$, free |
| what moves it | the boost | coarse-graining only |
| $N=0$ | the light cone | the pure states |
| invariant under | congruence of norm one | $*$-unitary conjugation |
| additive | $2\,\mathrm{Sc}$ | $2\,\mathrm{Sc}$ |
| multiplicative | the norm | the norm |

**The two columns are the same two lines of algebra with the names swapped.** On the material side the norm is pinned and the doubled scalar part runs: a particle has a definite mass and a frame-dependent energy. On the informational side that number is pinned and the norm runs: every state has unit total probability and the information varies from state to state.

**The slogan the corpus uses for the swap is exact.** Mass is what the frame cannot move; information is what the frame leaves free.

### Fixed and Running

**The slogan is exact, and it is easy to state one step too strongly.** *Mass is what the frame cannot move; information is what the frame leaves free* is correct, but it is correct about the sector's *pinned* coordinate and not about the algebra, and the difference decides whether a sentence is a theorem or an error.

**A congruence does the same thing in both sectors: it preserves $N$ and it moves $2\,\mathrm{Sc}$.**

| | material, $\mathbb{B}_{\Phi}$ | informational, $\mathbb{B}_{\Psi}$ |
| --- | --- | --- |
| pinned by the definition of the object | $N=-m^{2}$, the mass shell | $2\,\mathrm{Sc}=1$, the normalisation |
| $N$ of the element under a congruence | fixed | fixed |
| $2\,\mathrm{Sc}$ of the element under a congruence | runs, $2iE$ | runs |
| does the group preserve the pinned coordinate? | yes | no |
| what the sector's own reading does | stays put: $m$ does not run | must re-pin, and then runs |

**The row that carries the whole distinction is the fourth.** On $\mathbb{B}_{\Phi}$ the definition pins $N$ and the group preserves $N$, so a boost carries an on-shell element to another on-shell element of the same mass, and the sector's pinned reading is boost-invariant. On $\mathbb{B}_{\Psi}$ the definition pins $2\,\mathrm{Sc}$ and the group does not preserve it, so a boost carries a state *off its slice*: the image is a positive element of $\mathbb{B}_{\Psi}$ whose doubled scalar part is $\cosh\theta+\sinh\theta\,(\vec s_\Psi\cdot\vec u)$, not one.

**That is the mechanics of the running impurity, and it is why the re-pinning is not optional.** Divide the image by its own doubled scalar part and the radius moves by velocity addition, $r'=(r+\tanh\theta)/(1+r\tanh\theta)$, to $3.3\times10^{-16}$; the entropy read there moves with it. Neither the norm of the element nor the mass of a particle ever does.

**The inversion is a common error and it is worth naming.** A table that puts the running quantity on $N$ in the informational column, and the invariant on $2\,\mathrm{Sc}$, has the group backwards: a congruence preserves $N$ and moves $2\,\mathrm{Sc}$, in both sectors and without exception.

**So there are two statements, and only one of them is the slogan.**

**The first, and the correct one.** The frame cannot move $N$. It moves the slice, and the impurity read on the re-fixed slice therefore runs.

**The second, and the wrong one.** *A boost purifies a state*, or *a boost lowers its entropy* without qualification. A boost cannot purify anything: it leaves $N$ of the element fixed, and the only way to a lower re-pinned impurity is a different frame, not a different state.

**The mirror is therefore near and not perfect, and the imperfection is the subject's sharpest asymmetry.** In the material sector the coordinate the definition pins is also the coordinate the group preserves; in the informational sector it is not. Mass is pinned twice, by the definition and by the group. Normalisation is pinned once, by the definition alone, and the group spends it.

**Verified.** On shell, $N=-m^{2}$ at nine rapidities from $-2$ to $2$ to $1.8\times10^{-14}$ while $E$ runs from $1.60$ to $8.74$; a congruence with $\lvert N(U)\rvert=1$ preserves $N(\tilde{Ϛ}_\Psi)$ to $2.2\times10^{-16}$ while $2\,\mathrm{Sc}$ moves; and the re-pinned radius follows velocity addition to $3.3\times10^{-16}$.

## Two Traps

**The first trap is reading $N=0$ on $\mathbb{B}_{\Psi}$ as massless.** It is not. $N=0$ on the informational sector means pure. *Massless* names the N-null cone of the material sector, and the two cones are different subsets of different sectors even though they are written with the same equation. The corpus warns at the site: *Nullness here is nullness for the quaternionic norm of this algebra. It is not a statement that a pure state has zero energy, zero probability or zero norm for the Hermitian form, whose value on an idempotent is $\tfrac12$.* Confusing the two produces the false statement that a pure state is trivial.

**The second trap is reading $N$ off the normalised slice.** Off the slice $N$ is a form with a scale: doubling the state multiplies $N$ by four and does not touch the purity. The impurity reading needs the slice $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$, or the scale-free ratio

$$
\frac{N}{\bigl(\mathrm{Sc}\,\tilde{Ϛ}_\Psi\bigr)^{2}} ,
$$

which is $1-\lvert\vec s_\Psi\rvert^{2}$ on the slice and is unchanged on every positive multiple of the state, so it is a property of the state and not of the representative.

**This also settles an apparent conflict between two uses of one symbol.** $N=-m^{2}$ is a mass squared in the material reading and $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$ is an impurity at most $\tfrac14$ in the informational one. They are not two definitions. They are one form, read on two planes, in two sectors, with two different objects held fixed.

## The Sign as Classifier

**On the state cone the three signs are three verdicts.** Positivity of the state is $h_t\ge\lvert\vec h_\Psi\rvert$, which is $N\ge0$.

| the value | the verdict |
| --- | --- |
| $N>0$ | a valid mixed state |
| $N=0$ | pure; the boundary of the cone |
| $N<0$ | not a state: one eigenvalue is negative |

**This is the mirror of the material reading.** A physical particle has $N<0$ there, because the mass shell is $N=-m^{2}$. The same cone, read from the other side: the interior of the material cone is the region of negative $N$ and the interior of the state cone is the region of positive $N$.

## What Is Forced and What Is Dictionary

**Nine statements are forced by the algebra, and no physical reading enters.**

**The first.** $N$ is multiplicative, and therefore invariant under congruence by an element of norm one. This is algebra, and the numerical checks confirm it rather than establish it.

**The second.** On the normalised slice, $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=\lambda_+\lambda_-$, zero exactly at the idempotents and maximal at the centre. This follows from the eigenvalues of a $2\times2$ Hermitian matrix.

**The third.** The spectral entropy is a function of $N$ on the slice, by the monotone change of variable $\lambda_+=\tfrac12(1+\sqrt{1-4N})$.

**The fourth.** Multiplication by $i$ reverses the sign of $N$ and exchanges the two inertias. This is $i^{2}=-1$ and the centrality of $i$.

**The fifth.** On the slice the Born weight along a unit axis is linear in the state's vector, $p(\vec u)=\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr)$. This is $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+i\vec u)$ and one scalar part.

**The sixth.** The largest bias over the axes is the radius, $b_{\max}=\lvert\vec s_\Psi\rvert$. This is the Cauchy–Schwarz inequality for the real three-vector, and it is what makes the entropy a function of a measured number.

**The seventh.** The N-null set is closed under multiplication by any element on both sides, so it absorbs. This is multiplicativity read at zero.

**The eighth.** It is not closed under addition: $\tilde\Pi_{\mathrm{id},++}(\vec u)+\tilde\Pi_{\mathrm{id},--}(\vec u)=e_t$ is a sum of two N-null elements with norm one. So the cone is a multiplicative semigroup and not an ideal, and the word *ideal* applies to it only as a limit.

**The ninth.** No reversible motion follows the thermal path. A congruence with $\lvert N(U)\rvert=1$ preserves $N$, and $N=1/(4\cosh^{2}x)$ varies along the Gibbs path, so the path is not an orbit and thermalisation is necessarily non-invertible.

**Seven further statements are readings, and the corpus says so at the sites.** The identification of $N$ with *impurity* is a name for the eigenvalue product. The thermal reading requires the identification $\beta=1/T$ and the Gibbs construction. The concurrence formula imports the standard two-qubit expression for a pure pair; the framework computes the reduced state's norm and does not by itself define an entanglement measure. The identification of $\mathbb{B}_{\Psi}$ with the state space of a physical theory is the programme's step, not the algebra's. The reading of the radius as a speed, $r=\tanh\rho$, is the Klein model of velocity space: the algebra supplies the ball and the boost, not the word *velocity*. And the hemisphere of radius $\tfrac12$ is the Bures picture, imported by monotonicity; the corpus fixes its boundary value, not its interior. Last, the claim that no preparation reaches exact purity needs a premise about couplings that the algebra does not supply, as §*The Ideal Boundary* states. §*The Thermodynamic Reading* is downstream of the thermal reading: its path, its two ends, Curie's law and the Schottky form are consequences of the Gibbs formula, and they are conditional on it.

**A reader who wants the algebra and not the programme can keep the forced list and drop the readings.** Everything in §*The State Slice*, §*The Picture* and §*The Ideal Boundary* survives the drop except the words *entropy in the thermodynamic sense*, *temperature*, *entanglement*, *speed*, *Bures* and *unreachable in practice*.

## The Audit

**No contradiction was found between this article and the corpus after the restructuring.** The passages that state the same object were read at the sites, and they agree:

| the article | what it states |
| --- | --- |
| *Energy and Information* | the form is indefinite on both sectors, with inertia $(3,1)$ on $\mathbb{B}_{\Phi}$ and $(1,3)$ on $\mathbb{B}_{\Psi}$; the informational reading is the impurity; the four-row duality table, with $2\,\mathrm{Sc}$ in place of a trace |
| *States, Observables and the Born Weight* | $S_{\mathrm{lin}}=2\,\mathrm{Sc}(\tilde{Ϛ}-\tilde{Ϛ}^{2})=2N$; the spectral entropy; the eigenvalue product $\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)$; the four readings; the nullness warning |
| *What the Biquaternion Algebra Cannot Do* | a pure state has $N=0$ and is a zero divisor; a mixed state has $N\neq0$ and is invertible |
| *The Unit Metric in the Biquaternion Universe* | one metric $\delta_{{\imath}{\jmath}}=(1,1,1,1)$; the sign delivered by the coordinate; *there is no sign to pick* |
| *Frame and Metric Conventions* | one metric of four equal coefficients; rule 9, with the inertia $(n,m,r)$ and the excess $\sigma=n-m$ |
| *Algebra and Element Conventions* | an element is read in $\mathrm{Sc}$ and in $\langle\cdot\rangle_{\natural}$; *a trace is a cyclic functional, the matrix trace its standard carrier*; *a determinant is the multiplicative norm, the matrix determinant its standard carrier* |
| *Norm and Pairing Conventions* | the normalised state has matrix trace one; the factor two cancels in the pairing formula; the condition $\langle\tilde Q\rangle_{\natural}=0$ is the zero-divisor cone |
| *The N Norm: Mass, Angle and the Cone* | the mass is a level set of the norm on a sector, and the sector's form has inertia $(3,1)$ |

**The conventions this article obeys, and where each comes from.**

| the convention | the rule | the source |
| --- | --- | --- |
| one metric, $\delta_{{\imath}{\jmath}}=(1,1,1,1)$ | no count of directions is ever carried by the metric | *Frame and Metric Conventions*, rule 9 |
| inertia $(n,m,r)$, excess $\sigma=n-m$ | the count names a form, positive directions counted first | *Frame and Metric Conventions*, rule 9 |
| an element is read in $\mathrm{Sc}$ | the word *trace* takes its carrier from a matrix, a tensor, an operator or a module, never from an element | *Algebra and Element Conventions* |
| an element is read in $\langle\cdot\rangle_{\natural}$ | a determinant is the multiplicative norm of the algebra, the matrix determinant its standard carrier; the identity with the determinant of the image is the carrier statement | *Algebra and Element Conventions* |
| the zero-divisor cone | written as $\{\langle\tilde Q\rangle_{\natural}=0\}$, the vanishing of the determinant of the $2\times2$ image | *Algebra and Element Conventions* |
| multiplicativity | the property that separates the norm from the doubled scalar part | *Norm and Pairing Conventions* |

**Three wording cautions, and they are matters of naming, not of physics.**

**The first caution.** A sentence that says the form *has inertia $(1,3)$ on $\mathbb{B}_{\Psi}$* is correct. A sentence that says the metric, the interval or the norm *has* a count is not, because those objects take no such word. The count belongs to the form read on a plane.

**The second caution.** The entropy formula $S=h\bigl((1+\sqrt{1-4N})/2\bigr)$ is a function of $N$ alone *on the normalised slice*. Off the slice $N$ carries a scale and the formula needs the ratio of §*Two Traps*.

**The third caution.** The doubled scalar part and the norm are affinely related on the slice and must not be exchanged in words, because one rises with information and the other falls. And the name *impurity* carries a factor that the symbol does not: the literature's impurity is $1-\operatorname{tr}\tilde{Ϛ}_\Psi^{2}=\tfrac12\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=2N$, so a reader who takes the word from outside will be out by two unless the article has said which one it means. This article means $N$, and writes $2N$ wherever the linear entropy is the subject.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

**One form, $\langle\tilde Q\rangle_{\natural}=\sum_{\imath} Q_{\imath}^{2}$, is the interval on the material sector and the impurity on the informational one.** On the state slice $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=\lambda_+\lambda_-$, zero exactly on the pure states and maximal at the centre.

**It cannot be a probability.** It is indefinite and vanishes on a three-dimensional cone of nonzero elements. The positive form of the sector is the Hermitian form, of inertia $(4,0)$, and the two are affinely related on the slice.

**The entropy is a function of $N$ alone on the slice**, through $\lambda_+=\tfrac12(1+\sqrt{1-4N})$. The linear entropy is $2N$, the concurrence is $2\sqrt N$, and the thermal state gives $N=1/(4\cosh^{2}\beta\lvert\vec h_\Psi\rvert)$.

**$N$ is multiplicative and invariant under congruence of norm one.** The doubled scalar part is neither. That is why $N$ is the ledger entry, and the factor two belongs to the normalisation alone.

**The direction is a deficit.** High $N$ is low information. The purity, the positivity of a state and the saturation of the magnetisation are the same statement about the same number.

**The duality is one pair of operations with the roles exchanged.** Material: norm fixed, doubled scalar part free. Informational: doubled scalar part fixed, norm free.

**The picture is a cone and one of its slices.** The states are the inside of the N-null cone, the pure states are its surface, and the ball is the cut at $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$. On the slice $4N=1-\lvert\vec s_\Psi\rvert^{2}=1-b_{\max}^{2}$, where $b_{\max}$ is the largest bias $2p(\vec u)-1$ any axis gives. The radius is a speed, $r=\tanh\rho$ and $N=1/(4\gamma^{2})$, and the faithful drawing of the slice is a hemisphere of radius $\tfrac12$ whose latitude is the purity.

**The boundary is one cone with two populations.** Massless elements and pure states lie on it exactly. No invertible congruence crosses it, since the multiplier of $N$ under congruence is $\lvert N(U)\rvert^{2}$, and no finite boost reaches it, since $1-r'=(1-r)(1-t)/(1+rt)$. The N-null set absorbs multiplication on both sides and is not closed under addition, so it is an ideal only as a limit.

**Temperature is a rapidity.** The identification $\theta=\beta\lvert\vec h_\Psi\rvert$ makes the thermal family one renormalised congruence orbit of the centre: $r=\tanh\theta$ and $N=1/(4\cosh^{2}\theta)$, with rapidities adding and radii composing by the velocity-addition law. The orbit itself keeps $N=\tfrac14$; only the division by $2\,\mathrm{Sc}$ produces the running impurity, which is why the family is a family of frames.

**Temperature traverses the ball, and the third law is the far end of the traverse.** The Gibbs state is $\vec s_\Psi=-\tanh(\beta\lvert\vec h_\Psi\rvert)\vec u_\Psi$, with $N=1/(4\cosh^{2}x)$ and $x=\beta\lvert\vec h_\Psi\rvert$. $T=\infty$ is the centre, $N=\tfrac14$; $T=0$ is the boundary, $N=0$, reached only as a limit. Curie's law is the linear term, $\lvert\vec s_\Psi\rvert\approx\lvert\vec h_\Psi\rvert/T$; the entropy vanishes exponentially, $S_{\mathrm{vN}}\sim2xe^{-2x}$; and a central Hamiltonian makes the path a point, so the reading needs a gap.

**Four objections, and three are answered by existing articles.** No generator for the path (obstruction O18, and the path is excluded from the reversible group since it crosses level sets of $N$); no principle selecting the channel (unitality is exactly the fixing of the centre); the third law reproduced and not derived (the Nernst form is untouched); the level ceiling proved, not open (every module is a sum of two-dimensional copies, and infinite dimension is allowed). Only the selection of the channel is a genuine gap.

**Two traps, both named in the corpus.** $N=0$ on $\mathbb{B}_{\Psi}$ is pure and not massless; and $N$ reads as an impurity only on the normalised slice, or as the scale-free ratio.

**Nine statements are forced and seven are readings.** Multiplicativity, the eigenvalue product, the entropy as a function of $N$ on the slice, the sign reversal under $i$, the linear Born law, the maximal-bias identity, the absorption of the N-null set, its failure of additivity and the non-orbit character of the thermal path are algebra. Impurity, temperature, entanglement, the identification of the sector with a physical state space, the radius as a speed, the hemisphere and the practical unreachability of purity are the programme's.

## Summary of Notation

| item | reading |
| --- | --- |
| $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | the quaternionic norm; written $N$ in this article; the element-level reading |
| $\mathcal H(\tilde Q)=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ | the Hermitian form on the real coefficients; positive definite, inertia $(4,0)$; carries the probability |
| $\mathrm{Sc}\,\tilde Q$ | the scalar part of an element; the element-level reading where an array would be read in a trace |
| $2\,\mathrm{Sc}\,\tilde Q$ | the normalisation; equal to the matrix trace of $\mathsf M_2(\tilde Q)$, the factor two being the dimension of the image |
| $\tilde H_\Psi=h_t e_t+i\vec h_\Psi$ | a Hermitian element of $\mathbb{B}_{\Psi}$; $h_t$ and $\vec h_\Psi$ real |
| $N=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ | the norm on the informational sector; real, inertia $(1,3)$, excess $-2$ |
| $\tilde P_\Phi=iE\,e_t+\vec p$ | the four-momentum of the material sector |
| $-E^{2}+\lvert\vec p\rvert^{2}$ | the norm there; real, inertia $(3,1)$, excess $+2$ |
| $N(i\tilde Q)=-N(\tilde Q)$ | the switch between the sectors |
| $\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr)$ | a state; the Bloch vector $\vec s_\Psi$, $\lvert\vec s_\Psi\rvert\le1$; $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ |
| $N=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr)=\lambda_+\lambda_-$ | the impurity on the slice |
| $\lambda_\pm=\tfrac12\bigl(1\pm\lvert\vec s_\Psi\rvert\bigr)$ | the spectrum; also the two weights $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}),\quad 2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},--})$ along the state's own axis |
| $\tilde{Ϛ}_\Psi=\lambda_+\tilde\Pi_{\mathrm{id},++}(\vec u_{\vec s})+\lambda_-\tilde\Pi_{\mathrm{id},--}(\vec u_{\vec s})$ | the state as one axis and two weights |
| $\tilde{Ϛ}_\Psi-\tilde{Ϛ}_\Psi^{2}=N e_t$ | the defect from idempotency; central, and the product of the eigenvalues |
| $\mathcal H=\tfrac14\bigl(1+\lvert\vec s_\Psi\rvert^{2}\bigr)$ | the Hermitian form on the slice; twice it is the purity $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi^{2}$ |
| $S_{\mathrm{lin}}=2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi-\tilde{Ϛ}_\Psi^{2})=2N$ | the linear entropy |
| $S_{\mathrm{vN}}=h\bigl(\tfrac12(1+\sqrt{1-4N})\bigr)$ | the spectral entropy, a function of $N$ on the slice |
| $\mathcal C=2\sqrt N$ | the concurrence of a reduced state of a pure pair |
| $\vec s_\Psi=-\tanh(\beta\lvert\vec h_\Psi\rvert)\vec u_\Psi$ | the Gibbs state; $N=1/(4\cosh^{2}\beta\lvert\vec h_\Psi\rvert)$ |
| $N/(\mathrm{Sc}\,\tilde{Ϛ}_\Psi)^{2}$ | the scale-free impurity, valid off the slice |
| $p(\vec u)=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},++}(\vec u)\bigr)=\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr)$ | the Born weight of the outcome along the unit axis $\vec u$; one projection of the state's vector |
| $b_{\max}=\max_{\vec u}\bigl(2p(\vec u)-1\bigr)=\lvert\vec s_\Psi\rvert$ | the largest bias any axis gives; $S_{\mathrm{lin}}=\tfrac12\bigl(1-b_{\max}^{2}\bigr)$ |
| $\vec s_\Psi=\sum_i\bigl(2p(\vec u_i)-1\bigr)\vec u_i$ | the reconstruction of the state from three orthogonal axes |
| $r=\lvert\vec s_\Psi\rvert=\tanh\rho$, $\gamma=\cosh\rho$ | the radius as a speed; $N=1/(4\gamma^{2})$, $S_{\mathrm{lin}}=1/(2\gamma^{2})$ |
| $4N=1-\lvert\vec s_\Psi\rvert^{2}$ | the slice as the interior of the N-null cone, seen in section |
| $x=\beta\lvert\vec h_\Psi\rvert$ | the thermal parameter; $\vec s_\Psi=-\tanh x\,\vec u_\Psi$, $N=1/(4\cosh^{2}x)$, $S_{\mathrm{vN}}=\log2+\log\cosh x-x\tanh x$ |
| $N\bigl(U\tilde QU^{*}\bigr)=\lvert N(U)\rvert^{2}N(\tilde Q)$ | the sign of $N$ as a congruence invariant; unity when $N(U)=1$ |
| $N(AB)=0$ for $N(A)=0$ | absorption: the N-null set is closed under multiplication on both sides |
| $\lvert N(U)\rvert=1\Rightarrow N\bigl(U\tilde{Ϛ}_\Psi U^{*}\bigr)=N(\tilde{Ϛ}_\Psi)$ | reversible motion preserves $N$; the Gibbs path changes it, so no congruence follows that path |
| $\tilde\Pi_{\mathrm{id},++}(\vec u)+\tilde\Pi_{\mathrm{id},--}(\vec u)=e_t$ | the N-null set is not closed under addition; the cone is not an ideal |
| $\mathsf M_2(\tilde Q)=Q_tI_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ | the $2\times2$ image; $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, stated once in *Matrix Representations Conventions* |

## Proposed Articles

**The inventory of what this article's subject still owes, the article that would discharge each debt, and the place in the corpus where it belongs.** The placement column names the section of `physics.md` and the neighbour the new entry would follow, because the menus carry the editorial reading order and an article that no menu links sorts last.

| the article | what it would establish | where it goes | state |
| --- | --- | --- | --- |
| *The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics* | the coordinate list $(2\,\mathrm{Sc},\vec s_\Psi)$ attached to the informational element; the Lorentz action as the isometry group of the Klein ball; the failure on the Bures hemisphere; the non-invariance of the sliced entropy; the Wigner angle on the informational side | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Observables, states and forms* | **written:** `articles_physics/the-lorentz-group-on-the-bloch-ball.md` |
| *Bures Isometries of the Bloch Ball: Rotations, the Slice and the Conformal Boundary* | the polar split $U=LR$: $R$ unitary and Bures-isometric, $L$ Hermitian and Bures-distorting; trace preservation as the dividing line, so the three-way equivalence of Bures isometry, slice preservation and unitarity; the pole moving, the purity order reversing, the third law invisible and the conformal class surviving | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Observables, states and forms*, after *The Lorentz Group on the Bloch Ball* | **written:** `articles_physics/bures-isometries-of-the-bloch-ball.md` |
| *The Wigner Angle of Two Boosts: Closed Form, Axis and Composition* | the closed form for $\Omega$; the axis $\pm\vec u_1\times\vec u_2$; that the number is shared because it is a property of $\mathbb{B}$; the gyrogroup reading | *Biquaternion Universe Relativity* › *The Lorentz Transformation* › *The decompositions and the kinds of transformation* | **written:** `articles_physics/the-wigner-angle-of-two-boosts.md` |
| *The Gibbs Path Is Not a Group Orbit* | thermalisation excluded from the reversible group; the channel as the only possible generator; a thermodynamics of states rather than of motions | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Thermality* | **written:** `articles_physics/the-gibbs-path-is-not-a-group-orbit.md` |
| *Inverse Temperature as a Rapidity: Translation, Addition and the Common Bound* | $\theta=\beta\lvert\vec h_\Psi\rvert$ as the rapidity of the thermal family; the family as one renormalised congruence orbit of the centre; rapidities add and radii compose; the unreachability of $T=0$ and of the unit speed as one bound | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Thermality* | **written:** `articles_physics/inverse-temperature-as-a-rapidity.md` |
| *Impurity in a Boosted Frame: The Invariant and the Read Value* | that a congruence takes a state off its slice, and that the re-pinned impurity runs by velocity addition while $N$ of the element does not | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Thermality*, adjacent to the two above | **written:** `articles_physics/impurity-in-a-boosted-frame.md` |
| *The Wigner Rotation in a Single State and in a Traced Pair* | that no single state registers $R$; that only a comparison does; and what follows for frame-dependent entanglement | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *The action on the ball* | **written:** `articles_physics/the-wigner-rotation-in-a-single-state-and-in-a-traced-pair.md` |
| a section in *Quantum Thermodynamics in Biquaternionic Form* | the third law as the unattainability of the pure boundary: the three formulations, which one is proved and which imported, and the degenerate Hamiltonian with its residual entropy | *Relativistic Quantum Thermodynamics* › *The Ledger*, after *The Thermodynamics of a Quantum Fluid* | **written:** §*The Third Law in Three Formulations* in `articles_physics/quantum-thermodynamics-in-biquaternionic-form.md` — the Nernst form proved and shown to be $S=-N\log N+N+O(N^{2}\log N)$, unattainability imported and identified with the Gibbs path lying on no orbit, the absolute-entropy form refuted by $\vec h_\Psi=0$ giving $N=\tfrac14$ and $S=\log2$ at every $\beta$ |
| *Curie's Law for the Bloch Radius: Expansion, Error and Saturation* | the expansion and its error; saturation at the boundary; the degenerate case where no Curie law holds; the classical limit | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *Thermality* | **written:** `articles_physics/curies-law-for-the-bloch-radius-expansion-error-and-saturation.md` |
| *The Mass Shell and the Scalar Part: What a Congruence Preserves* | the asymmetry of §*Fixed and Running*: the definition and the group agree in one sector and disagree in the other, and that disagreement is the source of every running quantity on the informational side | *Biquaternion Universe Informational Quantum Physics* › *The Lorentz Transformation on the Informational Sector* › *The comparison and the open programme* | **written:** `articles_physics/the-mass-shell-and-the-scalar-part.md` |
| *Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank* | which channels occur, given the algebra; the centre as the ceiling of every channel; unitality as the fixing of the centre | *Biquaternion Universe Non Relativistic Approximation of Quantum Theory*, after *Quantum Channels and the Reversible/Irreversible Dichotomy* | **written:** `articles_physics/covariant-qubit-channels.md` — admission refused as a goal; simplicity makes multiplicativity equivalent to Choi rank one; covariance selects the mixture family with its three boundaries at $c=-\tfrac13$, $\lvert c\rvert=1$ and $\lambda\in[0,1]$; unitality gives the arrow $N'\ge N$; the rank staircase $1/2/4$ with $\mathbb{B}\otimes\mathbb{B}$ at $32$ real dimensions and $M_8$ at $128$ |
| a section in *Zero Divisors as a Physical Locus* | the congruence invariance of the sign of $N$: a material element never crosses the cone, a state never crosses the boundary | *Non Relativistic Approximation of Quantum Theory* › *Spin 0*, the article already there | **written:** §*What the flow preserves is the sign, not only the membership* in `articles_physics/zero-divisors-as-a-physical-locus-in-biquaternionic-form.md` |
| a section in *What the Biquaternion Algebra Cannot Do* | O18 with the sharper consequence: the Gibbs path lies on no orbit of any reversible motion | *Biquaternion Universe Relativity* › *The Biquaternion Universe and Its Objects* › *The two ledgers and the partition*, the article already there | **written:** *The sharper consequence: no reversible motion is a thermal motion* under O18 in `articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.md` |
| a section in *Thomas Precession as a Biquaternion Rotor Effect* | that Thomas precession is the differential of the Wigner angle along a path, not a second effect | *Biquaternion Universe Relativity* › *The Lorentz Transformation on the Material Sector* › *The motion*, the article already there | **written:** §*One Angle at Two Separations* in `articles_physics/thomas-precession-as-a-biquaternion-rotor-effect.md` |
| *Three Drawings of One Slice* | the flat ball, the Klein ball and the Bures hemisphere in one place | *Biquaternion Universe Relativity* › *The Biquaternion Universe and Its Objects* › *The sectors and the carriers* | deferred; would restate three articles |
| *Mass and Rapidity: One Entry Fee or Two* | whether $m$ on one sector and $\rho$ on the other are one quantity read twice | — | refused; blocked by O20, the algebra has no scale |

**One rule decides every entry.** An article is worth writing when it carries a theorem or a computation that no existing article carries. The fourteen entries now written each do; the deferred and the refused ones would not, and the corpus is already large enough that a restatement costs more than it buys.

**The fourteen written entries go to four places.** Six belong to the thermodynamics of the state, now split between `#### Thermality` in *Biquaternion Universe Relativity* and *From the Fluid Equations to the Thermodynamic Equations* in *Biquaternion Universe Action*, three to the informational subsections of the quantum theory menus, three to *Relativity* and two to *Biquaternion Universe*, because those are the places where the state slice is already read. The *Relativity* entries are the ones about the frame and not about the state: the shared group, the Wigner angle and the precession that differentiates it.

**One entry was blocked on an opening that turned out not to be needed.** *Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank* asked which channels occur, and the answer is that the algebra admits all of them, so the question had no content. It is written now, on the question that does have content: which channels are forced. The first entry, *The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics*, still asks what a congruence means when it is read on the ball rather than on spacetime, and that one does need a principle that selects structure rather than deriving it, as *What the Biquaternion Algebra Cannot Do* says under the heading of obstructions of dynamics and interpretation.

**The list, in the order they were written.**

1. *The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics.* It settles the largest number of sentences now standing as readings, and it is where the word *speed* either earns its place or does not.
2. *Bures Isometries of the Bloch Ball: Rotations, the Slice and the Conformal Boundary.* A theorem with a short proof and a large consequence, and it closes the question of what the hemisphere is for.
3. *The Wigner Angle of Two Boosts.* The closed form, the axis and the shared number.
4. *The Gibbs Path Is Not a Group Orbit.* The non-orbit theorem and the necessity of a channel.
5. *Inverse Temperature as a Rapidity: Translation, Addition and the Common Bound.* The renormalised orbit, the addition law and the one bound shared by $T=0$ and the unit speed.
6. *Impurity in a Boosted Frame.* What a boosted observer measures, and why the number runs while $N$ does not.
7. *The Wigner Rotation in a Single State and in a Traced Pair.* Short, and it prevents the error of reading $R$ off a single state.
8. *The Third Law in Three Formulations.* Now a section in *Quantum Thermodynamics in Biquaternionic Form*: the rate laws an article would have proved are in 5 and 9.
9. *Curie's Law for the Bloch Radius: Expansion, Error and Saturation.*
10. *The Mass Shell and the Scalar Part: What a Congruence Preserves.*
11. *Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank.* Now written: the question was reframed from admission to selection, and the answer is that covariance selects the mixture family, unitality supplies the arrow, and the Choi rank prices the loss of the product.

**The count is sixteen entries: ten articles, four sections, one deferred and one refused.** All ten articles are written and all four sections are written. One entry is deferred because it would restate three articles, and one is refused because O20 denies it a scale.

## Further Reading

- [Energy and Information: Four Conservation Laws from One Identity](../articles_physics/energy-and-information-four-conservation-laws-from-one-identity.html), for the duality table and the reading of the two ledgers.
- [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html), for $S_{\mathrm{lin}}=2N$, the four readings, the Gibbs state and the nullness warning.
- [What the Biquaternion Algebra Cannot Do](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), for the pure state as a zero divisor and the mixed state as invertible.
- [The Unit Metric in the Biquaternion Universe](../articles_physics/the-unit-metric-in-the-biquaternion-universe.html), for the one metric and the sign delivered by the coordinate.
- [Frame and Metric Conventions](../articles_physics/frame-and-metric-conventions.html), for rule 9, the inertia $(n,m,r)$ and the excess $\sigma$.
- [Algebra and Element Conventions](../articles_physics/algebra-and-element-conventions.html), for the reading of an element in $\mathrm{Sc}$ and in $\langle\cdot\rangle_{\natural}$.
- [Norm and Pairing Conventions](../articles_physics/norm-and-pairing-conventions.html), for the normalised state and the factor two.
- [The N Norm: Mass, Angle and the Cone](../articles_physics/the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the mass as a level set of the norm.
- [The Fubini–Study Geometry and the Biquaternion Norm](../articles_physics/the-fubini-study-geometry-and-the-biquaternion-norm.html), for the hemisphere, the latitude as purity and the distances on it.
- [Quantum Thermodynamics in Biquaternionic Form](../articles_physics/quantum-thermodynamics-in-biquaternionic-form.html), for the Gibbs state as a path in the ball, the potentials, the Schottky heat capacity and the KMS reading.
- [Quantum Channels and the Reversible–Irreversible Dichotomy](../articles_physics/quantum-channels-and-the-reversible-irreversible-dichotomy.html), for the Kraus decomposition and the GKSL generator that a thermal path would need.
- [The Qutrit Problem: Three-Level Systems Outside the Biquaternion Algebra](../articles_physics/the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra.html), for the level count, the module classification and the ceiling of §*The Fourth Remark*.
- [What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), for O18 and the other obstructions cited above.
