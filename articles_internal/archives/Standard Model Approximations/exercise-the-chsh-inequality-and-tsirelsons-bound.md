# __Exercise: The CHSH Inequality and Tsirelson's Bound__

----> <a href="exercise-the-chsh-inequality-and-tsirelsons-bound_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article is one of a series of **worked exercises** that illustrate quantum physics in two parallel presentations: the standard Hilbert-space formulation, and the biquaternion formulation developed in the companion articles. The goal is not to derive new physics, but to give a concrete, computationally explicit demonstration of the correspondence between the two formalisms.

Each exercise in the series is solved twice: first in the standard way, then in the biquaternion way. The results agree, as they must: the two formulations are the same mathematics in different notation.

The earlier exercises treated a single qubit, an entangled pair in the singlet state, the reduced state of one subsystem, and — in *Exercise: The Correlation Function of the Bell States* — the full spin correlation function of all four Bell states. This exercise uses that last result and goes one step further. It treats the **CHSH inequality** of Clauser, Horne, Shimony, and Holt (1969), which is the two-settings-per-party form of Bell's theorem and the inequality actually tested in the loophole-free experiments, and it derives the two numbers that give the inequality its content:

- the **classical bound** $|S| \le 2$, valid for every local hidden-variable model;
- the **quantum bound** $|S| \le 2\sqrt{2}$, Tsirelson's bound.

The exercise is built directly on the parent articles. The two-qubit arena — the tensor-product algebra $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, its trace, and the partial traces — is fixed by *Entangled Subsystems in the Biquaternion Framework*. The four Bell idempotents $\tilde\Pi_{\mathrm{id},\epsilon}$ and their classification by the sign pattern $\epsilon_1\epsilon_2\epsilon_3=+1$ are fixed by *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*. The correlation function

$$
E(\vec a_1, \vec b_1) = 4\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},\epsilon}\,\bigl((i\vec a_1)\otimes(i\vec b_1)\bigr)\right) = -\sum_{j\in\{x,y,z\}}\epsilon_j\,a_{1j} b_{1j}
$$

is the result of *Exercise: The Correlation Function of the Bell States*, and it is the input to every quantum computation below. No Bell idempotent is re-derived; the exercise applies the parent results.

Two honest statements belong in the introduction, and they are revisited at the end.

First, **the framework reproduces both bounds; it does not explain why nature stops at $2\sqrt{2}$.** The derivation below is the standard operator-norm argument, translated into the algebra. It shows that the quantum bound follows from the tensor-product structure and the $\pm1$ spectrum of the observables. It does not supply a principle, beyond that algebra, from which the value $2\sqrt{2}$ could be anticipated. The no-signaling maximum is $4$, and the framework — like ordinary quantum physics — offers no reason why the physical world realizes $2\sqrt{2}$ rather than $4$ other than the fact that it is quantum-mechanical.

Second, the sharp bound is obtained **after** the identification $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, by the spectral norm of that matrix algebra. The framework's own positive-definite quadratic form, the Euclidean form $\mathrm{Sc}(x x^{*})$ of the companion articles, is (up to the trace normalisation) the Frobenius norm of the matrix image, and it yields only the trivial bound $4$. This is a genuine gap in the framework's internal resources, and it is labelled as such in the biquaternion solution: the framework does not contain, by itself, the norm that gives Tsirelson's bound. What it contains is the algebra whose matrix representation carries that norm.

The conventions are those of the companion articles: the algebra, the invertibles, the sectors and the trace are those of *Algebra and Element Conventions* and *Norm and Pairing Conventions*, and none is restated here. On the tensor product the scalar part factorises, $\mathrm{Sc}(x\otimes y)=\mathrm{Sc}(x)\cdot\mathrm{Sc}(y)$, with $\mathrm{Sc}(e_t)=1$ and $\mathrm{Sc}(\vec e_{\imath})=0$; the trace of the $4\times4$ image, where it is used, is $4\,\mathrm{Sc}$. The isomorphism $\mathsf{M}_2$ is the one fixed by *Quantum Physics in Biquaternionic Form* (*Matrix Representations Conventions*, §*The $2\times2$ Pauli Representation*), whose image of $i\vec e_{\imath}$ is $\sigma_{\imath}$; the three Pauli matrices are written $\boldsymbol{\sigma}=(\sigma_1,\sigma_2,\sigma_3)$.

## The Exercise

Two spin-$\tfrac{1}{2}$ particles are prepared in one of the four **Bell states**, and the two particles are measured by two separated parties, Alice and Bob.

Alice chooses one of two unit directions $\vec a_1$ or $\vec a_2$; Bob chooses one of two unit directions $\vec b_1$ or $\vec b_2$. Each measurement has two outcomes, labelled $\pm1$. Write

$$
E(\vec a_1, \vec b_1) = \bigl\langle \bigl(\vec a_1\cdot\boldsymbol{\sigma}_1\bigr)\bigl(\vec b_1\cdot\boldsymbol{\sigma}_2\bigr)\bigr\rangle
$$

for the **correlation** of the two outcomes, where $\boldsymbol{\sigma}_1=\boldsymbol{\sigma}\otimes I$ and $\boldsymbol{\sigma}_2=I\otimes\boldsymbol{\sigma}$. The **CHSH combination** is

$$
S = E(\vec a_1, \vec b_1) - E(\vec a_1, \vec b_2) + E(\vec a_2, \vec b_1) + E(\vec a_2, \vec b_2).
$$

The exercise has four parts.

1. **The classical bound.** Show that every local hidden-variable model satisfies $|S|\le 2$.
2. **The quantum correlators.** Using the Bell idempotents and the correlation function of the parent articles, express $E(\vec a_1,\vec b_1)$ for each of the four Bell states and hence $S$ in terms of the measurement directions and the sign pattern $\epsilon$.
3. **The optimal configuration.** For the singlet, maximize $|S|$ over the four measurement directions and show that the maximum is $2\sqrt{2}$. Show that all four Bell states attain the same maximum.
4. **Tsirelson's bound.** Show that no quantum state — entangled, mixed, or otherwise — can exceed $|S|=2\sqrt{2}$.

The exercise is solved first in the standard formulation and then in the biquaternion formulation, in parallel steps.

## Solution in the Standard Formulation

### Step 1: The CHSH observables

For a unit vector $\vec a_1=(a_{11},a_{12},a_{13})$, write $A(\vec a_1)=\vec a_1\cdot\boldsymbol{\sigma}=\sum_j a_{1j}\sigma_j$ for the single-qubit observable, so that

$$
A(\vec a_1)\otimes I = \vec a_1\cdot\boldsymbol{\sigma}_1,\qquad I\otimes A(\vec b_1) = \vec b_1\cdot\boldsymbol{\sigma}_2 .
$$

Each $A(\vec a_1)$ is Hermitian with eigenvalues $\pm1$ and square $A(\vec a_1)^2=I$. Write

$$
A_1=A(\vec a_1),\quad A_2=A(\vec a_2),\quad B_1=B(\vec b_1),\quad B_2=B(\vec b_2)
$$

for short. The correlation is the expectation of the tensor-product observable $A_1\otimes B_1$, and the CHSH combination is the expectation of the **Bell operator**

$$
S = A_1\otimes B_1 - A_1\otimes B_2 + A_2\otimes B_1 + A_2\otimes B_2,
$$

so that $S=\langle S\rangle$. Every property of $S$ below is a property of the single Hermitian operator $S$.

Equivalently, one may expand in the Pauli-string basis. With the correlation matrix

$$
T_{j\imath} = \langle \sigma_j\otimes\sigma_{\imath}\rangle = \mathrm{Tr}\!\left(\rho\,\sigma_j\otimes\sigma_{\imath}\right),
$$

the correlation function is the bilinear form $E(\vec a_1,\vec b_1)=\vec a_1^T T\,\vec b_1$, and the CHSH combination is a quadratic expression in the four directions.

### Step 2: The classical bound

A **local hidden-variable model** assigns to each measurement a pre-existing outcome that depends on the measurement direction and on a shared variable $\upsilon_{\mathrm{hdd}}$ distributed with density $p(\upsilon_{\mathrm{hdd}})$:

$$
A_{\upsilon_{\mathrm{hdd}}}(\vec a_1),\; A_{\upsilon_{\mathrm{hdd}}}(\vec a_2),\; B_{\upsilon_{\mathrm{hdd}}}(\vec b_1),\; B_{\upsilon_{\mathrm{hdd}}}(\vec b_2) \in \{\pm1\},
\qquad
E(\vec a_1,\vec b_1) = \int d\upsilon_{\mathrm{hdd}}\,p(\upsilon_{\mathrm{hdd}})\,A_{\upsilon_{\mathrm{hdd}}}(\vec a_1)B_{\upsilon_{\mathrm{hdd}}}(\vec b_1).
$$

The outcomes for Alice depend only on $\vec a_1$ and $\upsilon_{\mathrm{hdd}}$; those for Bob only on $\vec b_1$ and $\upsilon_{\mathrm{hdd}}$. Substituting into $S$ and grouping by party,

$$
S = \int d\upsilon_{\mathrm{hdd}}\,p(\upsilon_{\mathrm{hdd}})\Bigl[\,A_{\upsilon_{\mathrm{hdd}}}(\vec a_1)\bigl(B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)-B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)\bigr)
+ A_{\upsilon_{\mathrm{hdd}}}(\vec a_2)\bigl(B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)+B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)\bigr)\Bigr].
$$

Fix $\upsilon_{\mathrm{hdd}}$. The two signs $B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)$ and $B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)$ are each $\pm1$, so exactly one of the two combinations $B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)-B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)$ and $B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)+B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)$ vanishes and the other is $\pm2$. Hence the bracket is $\pm2$ in absolute value for every $\upsilon_{\mathrm{hdd}}$, and

$$
\boxed{\;|S| \;\le\; \int d\upsilon_{\mathrm{hdd}}\,p(\upsilon_{\mathrm{hdd}})\cdot 2 \;=\; 2\;} .
$$

This is the classical (CHSH) bound. It is tight: the deterministic model $A_{\upsilon_{\mathrm{hdd}}}(\vec a_1)=A_{\upsilon_{\mathrm{hdd}}}(\vec a_2)=+1$, $B_{\upsilon_{\mathrm{hdd}}}(\vec b_1)=+1$, $B_{\upsilon_{\mathrm{hdd}}}(\vec b_2)=-1$ gives $S=2$.

### Step 3: The quantum correlators of the Bell states

The parent exercise computed the correlation function of each Bell state. Its result is

$$
E(\vec a_1, \vec b_1) = -\sum_{j\in\{x,y,z\}}\epsilon_j\,a_{1j} b_{1j} = \vec a_1^T T\,\vec b_1,
\qquad
T = -\mathrm{diag}(\epsilon_1,\epsilon_2,\epsilon_3),
$$

for the Bell state with sign pattern $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$, $\epsilon_1\epsilon_2\epsilon_3=+1$. The four patterns and their correlation matrices are:

| Bell state | $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$ | $T=-\mathrm{diag}(\epsilon)$ | $E(\vec a_1,\vec b_1)$ |
|---|---|---|---|
| $\lvert\tilde{Ξ}_\rangle$ | $(+1,+1,+1)$ | $\mathrm{diag}(-1,-1,-1)$ | $-\vec a_1\cdot\vec b_1$ |
| $\lvertΞ^{+}\rangle$ | $(-1,+1,-1)$ | $\mathrm{diag}(+1,-1,+1)$ | $a_{11}b_{11}-a_{12}b_{12}+a_{13}b_{13}$ |
| $\lvertΞ^{-}\rangle$ | $(+1,-1,-1)$ | $\mathrm{diag}(-1,+1,+1)$ | $-a_{11}b_{11}+a_{12}b_{12}+a_{13}b_{13}$ |
| $\lvert\tilde{Ξ}_\rangle$ | $(-1,-1,+1)$ | $\mathrm{diag}(+1,+1,-1)$ | $a_{11}b_{11}+a_{12}b_{12}-a_{13}b_{13}$ |

Only the singlet has $T=-I$ and hence the rotationally invariant correlation $E=-\vec a_1\cdot\vec b_1$. The other three have a correlation matrix with one diagonal entry of the opposite sign; their correlations depend on the directions.

Substituting into the CHSH combination, for a state with sign pattern $\epsilon$,

$$
S_\epsilon = -\sum_{j\in\{x,y,z\}}\epsilon_j\bigl(a_{1j}b_{1j} - a_{1j}b_{2j} + a_{2j}b_{1j} + a_{2j}b_{2j}\bigr).
$$

For the singlet, $\epsilon_j=+1$ for all $j$, so

$$
S_{\mathrm{sp}^-} = -\vec a_1\cdot\vec b_1 + \vec a_1\cdot\vec b_2 - \vec a_2\cdot\vec b_1 - \vec a_2\cdot\vec b_2
= -\vec a_1\cdot(\vec b_1-\vec b_2) - \vec a_2\cdot(\vec b_1+\vec b_2).
$$

### Step 4: The optimal configuration and the value $2\sqrt{2}$

Consider first the singlet. With $\vec b_1$ and $\vec b_2$ held fixed, the two terms in $S_{\mathrm{sp}^-}$ involve $\vec a_1$ and $\vec a_2$ separately, so each can be maximized independently over the unit sphere:

$$
\max_{|\vec a_1|=1}\bigl[-\vec a_1\cdot(\vec b_1-\vec b_2)\bigr] = |\vec b_1-\vec b_2|,
\qquad
\max_{|\vec a_2|=1}\bigl[-\vec a_2\cdot(\vec b_1+\vec b_2)\bigr] = |\vec b_1+\vec b_2| .
$$

Therefore

$$
\max_{|\vec a_1|=|\vec a_2|=1} S_{\mathrm{sp}^-} = |\vec b_1-\vec b_2| + |\vec b_1+\vec b_2|
= \sqrt{2-2c} + \sqrt{2+2c} = \sqrt{2}\left(\sqrt{1-c}+\sqrt{1+c}\right),
$$

with $c=\vec b_1\cdot\vec b_2$. The function is maximized at $c=0$, i.e. at $\vec b_1\perp\vec b_2$, where it takes the value $2\sqrt{2}$. The directions

$$
\vec a_1=\vec u_x,\quad \vec a_2=\vec u_z,\quad
\vec b_1=\frac{\vec u_x+\vec u_z}{\sqrt{2}},\quad \vec b_2=\frac{-\vec u_x+\vec u_z}{\sqrt{2}}
$$

realize this configuration, and direct substitution gives $S_{\mathrm{sp}^-}=-2\sqrt{2}$; reversing the signs of $\vec a_1$ and $\vec a_2$ gives $+2\sqrt{2}$.

Now consider the other three Bell states. They are related to the singlet by **local $*$-unitary operations**: the parent article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* shows that conjugating $\tilde\Pi_{\mathrm{id},Ξ^+}$ by the unit real quaternions $e_t,\vec e_x,\vec e_y,\vec e_z$ on the first factor permutes the four Bell idempotents. In Hilbert-space terms the four Bell states lie in a single local-$*$-unitary orbit. The CHSH maximum is invariant under local unitaries, because a local $*$-unitary simply maps the set of measurement directions onto itself; the maximum for each Bell state is therefore also $2\sqrt{2}$.

The explicit optimal configuration for a non-singlet Bell state is worth recording. Its correlation matrix $T=-\mathrm{diag}(\epsilon)$ has diagonal entries $T_{jj}=-\epsilon_j$, two of which are equal because $\epsilon_1\epsilon_2\epsilon_3=+1$ guarantees at least two equal signs. Choose the plane spanned by the two axes $j,k$ with $\epsilon_j=\epsilon_{\imath}$, put $\vec a_1,\vec a_2$ along those two axes, and put $\vec b_1,\vec b_2$ at $\pm45^\circ$ within that plane,

$$
\vec a_1=\vec u_j,\quad \vec a_2=\vec u_{\imath},\quad
\vec b_1=\frac{\vec u_j+\vec u_{\imath}}{\sqrt{2}},\quad \vec b_2=\frac{-\vec u_j+\vec u_{\imath}}{\sqrt{2}} .
$$

Then $S_\epsilon = \sqrt{2}\,(T_{jj}+T_{\imath\imath}) = -\sqrt{2}\,(\epsilon_j+\epsilon_{\imath}) = \mp 2\sqrt{2}$, so $|S_\epsilon|=2\sqrt{2}$. For example, $\lvertΞ^{+}\rangle$ with $\epsilon=(-1,+1,-1)$ uses the plane of $\vec u_x$ and $\vec u_z$ and gives $S=+2\sqrt{2}$; $\lvertΞ^{-}\rangle$ with $\epsilon=(+1,-1,-1)$ uses $\vec u_y,\vec u_z$; $\lvert\tilde{Ξ}_\rangle$ with $\epsilon=(-1,-1,+1)$ uses $\vec u_x,\vec u_y$. Thus **all four Bell states attain Tsirelson's bound**.

### Step 5: Tsirelson's bound

It remains to show that no state and no directions can do better than $2\sqrt{2}$. The proof is a single operator identity.

Start from the grouped form of the Bell operator,

$$
S = A_1\otimes(B_1-B_2) + A_2\otimes(B_1+B_2),
$$

and square it:

$$
S^2 = A_1^2\otimes(B_1-B_2)^2 + A_2^2\otimes(B_1+B_2)^2
+ A_1A_2\otimes(B_1-B_2)(B_1+B_2) + A_2A_1\otimes(B_1+B_2)(B_1-B_2).
$$

Now $A_1^2=A_2^2=I$, and the anticommutators give

$$
(B_1-B_2)^2 = 2I-\{B_1,B_2\},\qquad (B_1+B_2)^2 = 2I+\{B_1,B_2\},
$$

so the first two terms sum to $4\,I\otimes I$. In the cross terms,

$$
(B_1-B_2)(B_1+B_2) = [B_1,B_2],\qquad (B_1+B_2)(B_1-B_2) = -[B_1,B_2],
$$

so the cross terms collapse to $[A_1,A_2]\otimes[B_1,B_2]$. Hence the exact identity

$$
S^2 = 4\,I\otimes I + [A_1,A_2]\otimes[B_1,B_2] .
$$

The commutators can be evaluated in closed form. For two directions $\vec a_1,\vec a_2$ and $u=\vec a_1\times\vec a_2$,

$$
A_1A_2 = (\vec a_1\cdot\boldsymbol{\sigma})(\vec a_2\cdot\boldsymbol{\sigma})
= (\vec a_1\cdot\vec a_2)\,I + i\,(u\cdot\boldsymbol{\sigma}),
$$

so $[A_1,A_2]=2i\,(u\cdot\boldsymbol{\sigma})$; similarly $[B_1,B_2]=2i\,(v\cdot\boldsymbol{\sigma})$ with $v=\vec b_1\times\vec b_2$. Therefore

$$
S^2 = 4\,I\otimes I - 4\,(u\cdot\boldsymbol{\sigma})\otimes(v\cdot\boldsymbol{\sigma}).
$$

The eigenvalues of $(u\cdot\boldsymbol{\sigma})$ are $\pm|u|$, so the eigenvalues of the tensor product are $\pm|u||v|$, and those of $S^2$ are $4\bigl(1\mp|u||v|\bigr)$. Since $|u|=|\sin\theta_{a_1a_2}|\le1$ and $|v|=|\sin\theta_{b_1b_2}|\le1$, the largest eigenvalue of $S^2$ is at most $8$, and every eigenvalue of $S$ is bounded in absolute value by $2\sqrt{2}$:

$$
\boxed{\;\|S\| \le 2\sqrt{2}\;}.
$$

For any state $\rho$, the expectation $\langle S\rangle=\mathrm{Tr}(\rho S)$ is a convex combination of the eigenvalues of $S$, so $|S|=|\langle S\rangle|\le 2\sqrt{2}$. This is Tsirelson's bound (Cirel'son, 1980). It is saturated, as Step 4 showed, by every Bell state at $\vec a_1\perp\vec a_2$, $\vec b_1\perp\vec b_2$ with the optimal relative orientation.

## Solution in the Biquaternion Formulation

### Step 1: The CHSH element

In the biquaternion framework the two-qubit observables live in $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}\subset\mathbb{B}\otimes\mathbb{B}$. The single-qubit observable along $\vec a_1$ is the Hermitian element $i\vec a_1=i\sum_j a_{1j} \vec e_j$, whose image under the isomorphism is $\vec a_1\cdot\boldsymbol{\sigma}$. The correlation observable of the parent exercise is

$$
H_{ab} = (i\vec a_1)\otimes(i\vec b_1),
$$

and the correlation is the tensor-product Hermitian form, read as the Hermitian pairing $E(\vec a_1,\vec b_1)=4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\, H_{ab}^{*})$.

Assembling the four settings, the **CHSH element** is

$$
\mathcal{S}
= (i\vec a_1)\otimes(i\vec b_1) - (i\vec a_1)\otimes(i\vec b_2)
+ (i\vec a_2)\otimes(i\vec b_1) + (i\vec a_2)\otimes(i\vec b_2),
$$

a single Hermitian element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$. The glyph carries no tilde: the tilde marks an element of $\mathbb{B}$ read as a four-vector, with its scalar part beside its vector part, and $\mathcal{S}$ is an element of the tensor square, with no $e_t\otimes e_t$ term. Because the isomorphism $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ carries $i\vec a_1$ to $\vec a_1\cdot\boldsymbol{\sigma}$ and respects the tensor product, it carries $\mathcal{S}$ to the Bell operator $S$ of the standard formulation. The CHSH combination is therefore the Born pairing of the state with one element of the algebra,

$$
S = 4\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},\epsilon}\,\mathcal{S}\bigr),
$$

and every statement about $S$ is a statement about $\mathcal{S}$.

### Step 2: The expectation on a Bell idempotent

By linearity of the plain form, the expectation of $\mathcal{S}$ on $\tilde\Pi_{\mathrm{id},\epsilon}$ is the CHSH combination of the four single-setting correlations. The parent result $E(\vec a_1,\vec b_1)=-\sum_j\epsilon_j a_{1j}b_{1j}$ gives immediately

$$
S_\epsilon = -\sum_{j\in\{x,y,z\}}\epsilon_j\bigl(a_{1j}b_{1j} - a_{1j}b_{2j} + a_{2j}b_{1j} + a_{2j}b_{2j}\bigr),
$$

which is exactly the standard expression of Step 3. For the singlet, $\epsilon_j=+1$, and

$$
S_{\mathrm{sp}^-} = -\vec a_1\cdot\vec b_1 + \vec a_1\cdot\vec b_2 - \vec a_2\cdot\vec b_1 - \vec a_2\cdot\vec b_2
= -\vec a_1\cdot(\vec b_1-\vec b_2) - \vec a_2\cdot(\vec b_1+\vec b_2).
$$

The optimization of Step 4 is then carried out in the algebra exactly as before, since it uses only the real vectors $\vec a_1,\vec a_2,\vec b_1,\vec b_2$ and the bilinear form. The result is the same: $|S_\epsilon|=2\sqrt{2}$ for every Bell state.

It is worth recording the same content in the language of **joint probabilities**, because that is the form in which the CHSH combination enters the operational discussion of the companion article *The Quantum–Classical Divide in the Biquaternion Framework*. With the single-qubit idempotents $\tilde\Pi_{\mathrm{id}}(\pm\vec a_1)=\tfrac12(e_t\pm i\vec a_1)$, the joint probability of outcomes $\pm,\pm$ is the Born pairing applied twice:

$$
p_\epsilon(\pm,\pm\mid\vec a_1,\vec b_1)
= 4\,\mathrm{Sc}\Bigl(\tilde\Pi_{\mathrm{id},\epsilon}\,\bigl(\tilde\Pi_{\mathrm{id}}(\pm\vec a_1)\otimes \tilde\Pi_{\mathrm{id}}(\pm\vec b_1)\bigr)\Bigr).
$$

Expanding the product of idempotents gives $p(+,+)=p(-,-)=\tfrac14\bigl(1+E(\vec a_1,\vec b_1)\bigr)$ and $p(+,-)=p(-,+)=\tfrac14\bigl(1-E(\vec a_1,\vec b_1)\bigr)$ — the cross terms vanish because the single-particle expectations $\langle\sigma_j\otimes I\rangle$ and $\langle I\otimes\sigma_{\imath}\rangle$ are zero in every Bell state — and the CHSH combination is the corresponding combination of joint probabilities,

$$
S = \bigl[p(++)+p(--)-p(+-)-p(-+)\bigr]_{\vec a_1,\vec b_1}
-\bigl[p(++)+p(--)-p(+-)-p(-+)\bigr]_{\vec a_1,\vec b_2}
+\cdots .
$$

### Step 3: The square of the CHSH element

The counterpart of the standard identity $S^2=4I+[A_1,A_2]\otimes[B_1,B_2]$ is a clean computation in $\mathbb{B}\otimes\mathbb{B}$. Collecting terms,

$$
\mathcal{S}
= -\vec a_1\otimes(\vec b_1-\vec b_2) - \vec a_2\otimes(\vec b_1+\vec b_2).
$$

Write $X=\vec a_1\otimes(\vec b_1-\vec b_2)$ and $Y=\vec a_2\otimes(\vec b_1+\vec b_2)$, so that $\mathcal{S}=-(X+Y)$ and

$$
\mathcal{S}^2 = X^2 + Y^2 + XY + YX .
$$

Each term is evaluated with the quaternion multiplication rules. First, $\vec a_1^2=-e_t$ and $(\vec b_1-\vec b_2)^2=-|\vec b_1-\vec b_2|^2e_t=-2(1-c)e_t$ with $c=\vec b_1\cdot\vec b_2$, so

$$
X^2 = \vec a_1^2\otimes(\vec b_1-\vec b_2)^2 = (-e_t)\otimes\bigl(-2(1-c)e_t\bigr) = 2(1-c)\,e_t\otimes e_t .
$$

Similarly, $(\vec b_1+\vec b_2)^2=-2(1+c)e_t$, so

$$
Y^2 = 2(1+c)\,e_t\otimes e_t,
\qquad
X^2+Y^2 = 4\,e_t\otimes e_t .
$$

For the cross terms, the anti-commutativity of distinct quaternion units gives

$$
(\vec b_1-\vec b_2)(\vec b_1+\vec b_2) = [\vec b_1,\vec b_2] = 2\,(\vec b_1\times\vec b_2),
\qquad
(\vec b_1+\vec b_2)(\vec b_1-\vec b_2) = -[\vec b_1,\vec b_2],
$$

and therefore

$$
XY+YX = [\vec a_1,\vec a_2]\otimes 2(\vec b_1\times\vec b_2) = 4\,(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2).
$$

Collecting the pieces,

$$
\boxed{\;\mathcal{S}^2
= 4\Bigl(e_t\otimes e_t + (\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2)\Bigr)\;}.
$$

This is the biquaternion form of the Bell-operator identity. The square of the CHSH element is the identity of the algebra plus a single tensor product of two cross products.

### Step 4: The bound, and a gap in the framework's own norms

Under the isomorphism, a pure quaternion $u=\sum_j u_j \vec e_j$ maps to $-i\,(u\cdot\boldsymbol{\sigma})$, so

$$
(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2)
\;\longmapsto\;
-(u\cdot\boldsymbol{\sigma})\otimes(v\cdot\boldsymbol{\sigma}),
\qquad
u=\vec a_1\times\vec a_2,\;\; v=\vec b_1\times\vec b_2 .
$$

The image of $\mathcal{S}^2$ is therefore $4\bigl[I\otimes I-(u\cdot\boldsymbol{\sigma})\otimes(v\cdot\boldsymbol{\sigma})\bigr]$, with eigenvalues $4(1\mp|u||v|)$; the eigenvalues of the image of $\mathcal{S}$ are $\pm2\sqrt{1\mp|u||v|}$, and the largest of these is $2\sqrt{1+|u||v|}\le2\sqrt{2}$ because $|u||v|=|\sin\theta_{a_1a_2}||\sin\theta_{b_1b_2}|\le1$. Hence the Born pairing obeys $|4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\,\mathcal{S})|\le2\sqrt{2}$ for every Bell state, and — the operator-norm argument being state-independent — for every state of the two-qubit algebra, pure or mixed. Tsirelson's bound is recovered.

It is at this point that the gap flagged in the introduction becomes concrete. The bound above is a statement about **eigenvalues of the matrix image**, i.e. about the spectral norm of $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$. The framework's own positive-definite norm — the Euclidean form $\mathrm{Sc}(x x^{*})$ of the companion articles, which corresponds to the Frobenius norm of the matrix image — is not strong enough to give it. Indeed, applying $4\,\mathrm{Sc}$ to the boxed identity,

$$
4\,\mathrm{Sc}\bigl(\mathcal{S}^2\bigr) = 16\,\mathrm{Sc}(e_t\otimes e_t) + 16\,\mathrm{Sc}\bigl((\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2)\bigr) = 16 + 0 = 16,
$$

because the cross-product factor has zero scalar part in each tensor factor. The Frobenius norm of $\mathcal{S}$ is accordingly $4$ for every configuration, and the Cauchy–Schwarz bound on the Born pairing with a state of unit Frobenius norm is $|S|\le4$ — the trivial no-signaling bound, not $2\sqrt{2}$. The Euclidean form does not distinguish the singlet's alignment of the four settings from a generic one. The sharp bound requires the spectral norm, and that norm is carried by the matrix representation, not by the algebra's own quadratic form. We leave this as a labelled gap rather than presenting the algebra as if it contained the bound on its own.

## The Three Bounds

The CHSH combination is confined by three different values, and the gap between the first two is the content of Bell's theorem.

| Bound | Value of $|S|$ | Assumption |
|---|---|---|
| Classical (CHSH) | $2$ | pre-existing local outcomes, shared $\upsilon_{\mathrm{hdd}}$ |
| Quantum (Tsirelson) | $2\sqrt{2}$ | states in $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$, observables with spectrum $\{\pm1\}$ |
| No-signaling (algebraic) | $4$ | each $E\in[-1,1]$, marginals well defined |

The classical value is attained by deterministic local models (Step 2). The quantum value is attained by every Bell state (Step 4), and cannot be exceeded by any quantum state (Step 5). The no-signaling value $4$ is attained by the Popescu–Rohrlich box, the hypothetical device whose correlators, in the sign convention used here, are

$$
E(\vec a_1,\vec b_1)=+1,\quad E(\vec a_1,\vec b_2)=-1,\quad E(\vec a_2,\vec b_1)=+1,\quad E(\vec a_2,\vec b_2)=+1,
$$

so that $S=1-(-1)+1+1=4$; its single-party outcomes are unbiased, so it cannot transmit a signal. Quantum physics permits $2\sqrt{2}$ and forbids $4$; the framework reproduces the quantum value and, like standard quantum physics, does not explain why the world realizes $2\sqrt{2}$ rather than the algebraic maximum.

## What the Biquaternion Solution Illustrates

**1. The CHSH combination is one element of the algebra.** In the standard formulation the Bell operator is a sum of four tensor products of Pauli observables. In the framework it is the single Hermitian element $\mathcal{S}\in\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$, and the CHSH quantity is its Born pairing with the state. The inequality is a statement about the spectrum of one algebraic element.

**2. Its square is the identity plus one cross term.** The identity $\mathcal{S}^2=4\bigl(e_t\otimes e_t+(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2)\bigr)$ is the biquaternion content of Tsirelson's bound. The cross products are the only place the two parties' settings meet, and it is their bounded length, $|\vec a_1\times\vec a_2|\le1$ and $|\vec b_1\times\vec b_2|\le1$, that caps the violation.

**3. The four Bell states are a single local-$*$-unitary orbit, and they all saturate the bound.** The orbit statement is a result of the Bell-basis parent article; the invariance of the CHSH maximum under local unitaries transfers the singlet's value $2\sqrt{2}$ to its three companions. The explicit non-singlet configurations of Step 4 use the measurement plane spanned by the two equal-sign entries of $\epsilon$.

**4. The Born rule applied twice gives the joint statistics.** The joint probabilities $p(\pm,\pm\mid\vec a_1,\vec b_1)$ are readings of the Hermitian form, with products of two idempotents, and the correlator is their signed sum. This is the pattern the companion article on the quantum–classical divide cites.

**5. The framework reproduces, and does not explain, the bound.** The derivation is the standard operator-norm argument in a different notation. The framework supplies a clean home for the statement — the square of one element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$ — but not a new reason for the value. Where the framework's own norm is used, it yields only the trivial bound $4$; the sharp value comes from the spectral norm of the matrix representation.

## Further Problems

**Problem 1 (Werner states and the threshold for violation).** Consider the two-qubit Werner state

$$
\tilde{Ϛ}_{\Psi,p} = p\,\tilde\Pi_{\mathrm{id,singlet}} + (1-p)\,\tfrac14\,e_t\otimes e_t,
\qquad 0\le p\le1 .
$$

Compute its correlation matrix and show that the maximal CHSH value is $2\sqrt{2}\,p$. Deduce that the state violates the CHSH inequality exactly when $p>1/\sqrt{2}$. Verify also that the maximally mixed state ($p=0$) has $T=0$ and gives $S=0$, well within the classical bound.

**Problem 2 (The algebraic maximum and the Popescu–Rohrlich box).** Write down the four correlators of the Popescu–Rohrlich box and verify that they give $|S|=4$ while all four single-party marginals are unbiased. Explain, using the eigenvalue computation of Step 5, why no choice of $\pm1$ observables on $\mathbb{C}^2\otimes\mathbb{C}^2$ can realize those four correlators: what constraint on $|u|$ and $|v|$ does the derivation impose?

**Problem 3 (Product states do not violate).** For the product state $\tilde\Pi_{\mathrm{id}}(\vec u_3)\otimes \tilde\Pi_{\mathrm{id}}(\vec u_4)$ of two qubits, with unit directions $\vec u_3,\vec u_4$, compute $E(\vec a_1,\vec b_1)$ and show that $|S|\le2$ for all directions, with the classical value $2$ attainable. Where in the biquaternion computation does the factorization of the state enter?

**Problem 4 (Verification of the square identity on the optimal configuration).** Evaluate $\mathcal{S}^2$ of Step 3 at $\vec a_1\perp\vec a_2$, $\vec b_1\perp\vec b_2$, and verify directly that its image has eigenvalue $8$ — so that $\mathcal{S}$ has eigenvalue $2\sqrt{2}$ — and that the singlet idempotent is a corresponding eigen-idempotent. This is the algebraic form of the statement that the bound is saturated.

**Problem 5 (The correlation matrix and the stabilisers).** Using $T_{jj}=-\epsilon_j$ and the stabiliser operators $S_j=-\vec e_j\otimes\vec e_j$ of the Bell-basis parent article, express the CHSH combination for a Bell state in terms of the stabiliser eigenvalues. Confirm that the optimal directions for each state are those that weight the two equal-sign eigenvalues equally.

**Problem 6 (Open: a framework-internal reason for $2\sqrt{2}$).** The derivation above obtains the bound from the spectral norm of the matrix image of $\mathcal{S}$. Is there a principle internal to the biquaternion algebra — a condition on elements of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$ stated without passing to $M_4(\mathbb{C})$ — from which $2\sqrt{2}$, and not $4$, follows? The framework's own quadratic form does not do it (Step 4). This is left open; it is the framework's version of the standard question of why nature does not permit the no-signaling maximum.

## Summary

The CHSH inequality is the two-settings-per-party form of Bell's theorem, and this exercise derived its classical bound, its quantum bound, and the quantum correlators that produce it.

In the **standard formulation**, the CHSH combination is the expectation of the Bell operator $S=A_1\otimes B_1-A_1\otimes B_2+A_2\otimes B_1+A_2\otimes B_2$. Every local hidden-variable model gives $|S|\le2$, because for each value of the shared variable one of the combinations $B_1-B_2$, $B_1+B_2$ vanishes. The Bell-state correlators $E(\vec a_1,\vec b_1)=-\sum_j\epsilon_j a_{1j}b_{1j}$ give $S_{\mathrm{sp}^-}=-\vec a_1\cdot(\vec b_1-\vec b_2)-\vec a_2\cdot(\vec b_1+\vec b_2)$ for the singlet, whose maximum over directions is $|\vec b_1-\vec b_2|+|\vec b_1+\vec b_2|=\sqrt2(\sqrt{1-c}+\sqrt{1+c})\le2\sqrt2$. The exact operator identity $S^2=4I+[A_1,A_2]\otimes[B_1,B_2]$, evaluated with $[A_1,A_2]=2i(u\cdot\boldsymbol{\sigma})$, $[B_1,B_2]=2i(v\cdot\boldsymbol{\sigma})$, gives eigenvalues bounded by $2\sqrt2$ for every state. This is Tsirelson's bound, and it is saturated by all four Bell states at $\vec a_1\perp\vec a_2$, $\vec b_1\perp\vec b_2$.

In the **biquaternion formulation**, the CHSH combination is the Born pairing of the state with the single Hermitian element

$$
\mathcal{S}
= (i\vec a_1)\otimes(i\vec b_1) - (i\vec a_1)\otimes(i\vec b_2)
+ (i\vec a_2)\otimes(i\vec b_1) + (i\vec a_2)\otimes(i\vec b_2),
$$

and the parent correlation function gives the same $S_\epsilon$ as the standard formulation. The Bell-operator identity becomes the algebra identity

$$
\mathcal{S}^2 = 4\Bigl(e_t\otimes e_t + (\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2)\Bigr),
$$

whose image has eigenvalues $4(1\mp|u||v|)$; the bound $|u||v|\le1$ gives Tsirelson's value $2\sqrt2$. The CHSH quantity is thus a statement about the square of one element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$, and the four Bell states, being a single local-$*$-unitary orbit, all attain the bound.

Two limitations are recorded rather than smoothed over. First, the framework reproduces Tsirelson's bound without explaining why the physical value is $2\sqrt2$ and not the no-signaling maximum $4$. Second, the sharp bound is obtained by the spectral norm of the matrix representation $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$; the framework's own Euclidean form gives only $|S|\le4$, as $\mathrm{Tr}(\mathcal{S}^2)=16$ shows. The framework contains the algebra whose representation carries Tsirelson's bound; it does not contain that bound as a property of its quadratic form alone.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ | Two-qubit tensor-product algebra |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states, observables) |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, cyclic products |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $2\,\mathrm{Sc}(\tilde H_\Psi)$ | Trace of the $2\times2$ image of one element |
| $4\,\mathrm{Sc}(x\otimes y)=4\,\mathrm{Sc}(x)\mathrm{Sc}(y)$ | Trace of the $4\times4$ image on the tensor product |
| $e_t\mapsto I_2,\ \vec e_{\imath}\mapsto-i\sigma_{\imath}$ | Isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$; image of $i\vec e_{\imath}$ is $\sigma_{\imath}$ |
| $\vec a_1,\vec a_2,\vec b_1,\vec b_2$ | Alice's and Bob's measurement directions |
| $A_1=\vec a_1\cdot\boldsymbol{\sigma},\ A_2=\vec a_2\cdot\boldsymbol{\sigma},\ B_1=\vec b_1\cdot\boldsymbol{\sigma},\ B_2=\vec b_2\cdot\boldsymbol{\sigma}$ | Single-qubit observables, spectrum $\{\pm1\}$ |
| $\tilde\Pi_{\mathrm{id},\epsilon}=\tfrac14(e_t\otimes e_t+\sum_j\epsilon_j\,\vec e_j\otimes\vec e_j)$ | Bell idempotent, $\epsilon_1\epsilon_2\epsilon_3=+1$ |
| $E(\vec a_1,\vec b_1)=4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\,((i\vec a_1)\otimes(i\vec b_1)))=-\sum_j\epsilon_j a_{1j}b_{1j}$ | Correlation function |
| $T_{j\imath}=\langle\sigma_j\otimes\sigma_{\imath}\rangle=-\epsilon_j\delta_{j\imath}$ | Correlation matrix of a Bell state |
| $S=E(\vec a_1,\vec b_1)-E(\vec a_1,\vec b_2)+E(\vec a_2,\vec b_1)+E(\vec a_2,\vec b_2)$ | CHSH combination |
| $S=A_1\otimes B_1-A_1\otimes B_2+A_2\otimes B_1+A_2\otimes B_2$ | Bell operator |
| $S^2=4I+[A_1,A_2]\otimes[B_1,B_2]=4I-4(u\cdot\boldsymbol{\sigma})\otimes(v\cdot\boldsymbol{\sigma})$ | Operator identity behind the bound |
| $\mathcal{S}$ | CHSH element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$ |
| $\mathcal{S}^2=4(e_t\otimes e_t+(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2))$ | Biquaternion square identity |
| $u=\vec a_1\times\vec a_2,\ v=\vec b_1\times\vec b_2$ | Cross products controlling the bound |
| $\lvert S\rvert\le2$ | Classical (CHSH) bound |
| $\lvert S\rvert\le2\sqrt{2}$ | Tsirelson's bound |
| $\lvert S\rvert\le4$ | No-signaling (algebraic) bound |

## Further Reading

- J. S. Bell, "On the Einstein–Podolsky–Rosen paradox," *Physics* **1** (1964) 195–200, for Bell's theorem.
- J. F. Clauser, M. A. Horne, A. Shimony, and R. A. Holt, "Proposed experiment to test local hidden-variable theories," *Physical Review Letters* **23** (1969) 880–884, for the CHSH inequality.
- B. S. Cirel'son (Tsirelson), "Quantum generalizations of Bell's inequality," *Letters in Mathematical Physics* **4** (1980) 93–100, for the bound $2\sqrt{2}$.
- A. Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for the operator-norm derivation of the quantum bound.
- S. Popescu and D. Rohrlich, "Quantum nonlocality as an axiom," *Foundations of Physics* **24** (1994) 379–385, for the no-signaling maximum $4$.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the CHSH inequality and Tsirelson's bound in the standard formalism.
- The companion articles of this series: [Introduction to the Biquaternion Universe](../../../articles_physics/introduction-to-the-biquaternion-universe.html), [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html), [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html), [Entangled Subsystems in the Biquaternion Framework](the-native-qubit-and-the-defining-module-of-the-biquaternion-algebra.html), *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*, [Exercise: The Correlation Function of the Bell States](exercise-the-correlation-function-of-the-bell-states.html), and [The Quantum–Classical Divide in the Biquaternion Framework](../../../articles_physics/the-quantum-classical-divide-in-the-biquaternion-framework.html).
