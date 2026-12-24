# __Classical Information Theory: Entropy, Rate and Capacity__

## Introduction

Information theory counts the number of bits needed to describe, transmit or recover a finite object. Its central quantity is the Shannon entropy, the average surprise of a finite random variable; its central asymptotic statements are the source-coding theorem, which identifies the entropy as the compressed rate of a source, and the noisy-channel coding theorem, which identifies the capacity as the largest rate of reliable transmission. This article is the lead of the classical wing: it fixes the definitions, the inequalities and the coding statements used by the other articles, and it is the public statement of the Shannon entropy cited by *The Probabilistic Method* and the rate and capacity deferred by *Linear Codes over Finite Fields*.

**Scope and division of labour.** This article is the classical Shannon/asymptotic lead of the Informational Theory category. The category has two wings: the General Theory wing, which is classical and asymptotic and whose classical lead is this article, and the Finite-Dimensional Theory wing, whose lead is [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html); the parent lead of the category is [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html). The [Informational Theory on Biquaternions series](biquaternion-information-theory-states-entropy-and-relative-entropy.html) is the specialisation of the finite-dimensional wing at $\mathbb B\cong M_2(\mathbb C)$, and the general-dimension theorem articles are outside the category. The sibling category **Material Theory** treats the anti-fixed sector of an algebra with involution; its parent lead is [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), its wings are [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html) and [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html), and the biquaternion material series is its instance. The general-dimension theorem articles (Schmidt decomposition, MUB/Kochen–Specker, no-cloning/no-deleting, Bell operator bounds) are physics-owned and are not lifted from this category.

**Order of the 14.** The menu groups the classical wing under *Classical Information Theory*, *Entropy Methods and Counting*, *Thermality and Modular Theory*, *Tensor Asymptotics and the Spectral Order* and *Codes and Capacity*: classical Shannon and the asymptotic theorems, the entropy methods, operator-algebra thermality and the modular flow, and tensor rank and the asymptotic spectrum. This article is the lead of *Classical Information Theory*.

**Conventions of the information-theory category.**

| Item | Convention |
|---|---|
| Entropy base | Bits in Part V classical and coding statements; nats in the biquaternion series; $1$ bit $=\ln 2$ nats; every display names the base when it is not the article's default |
| State | A distribution $p$ in Part V; a positive Hermitian element $\tilde\rho\in\mathbb B_\Psi$ with $2\,\mathrm{Sc}\,\tilde\rho=1$ in the biquaternion series and physics (physics also writes $\tilde{Ϛ}_\Psi$ for the same object) |
| Trace | $2\,\mathrm{Sc}$ on one factor; $2^n\,\mathrm{Sc}$ on $\mathbb B^{\otimes n}$ equals the matrix trace of $M_{2^n}(\mathbb C)$ |
| Channel | A stochastic channel in Part V; a completely positive trace-preserving map in the biquaternion series and physics |
| Relative entropy | Shannon $D(p\|q)$ in Part V; the Umegaki form $2\,\mathrm{Sc}\,\tilde\rho(\log\tilde\rho-\log\sigma)$ in the biquaternion series |
| Informational sector | The Hermitian slice $\mathbb B_\Psi$ when the algebra is meant; the physics construction and menu subsection also use the phrase, and the two uses are distinguished by context |

Logarithms in this article are base $2$ unless stated otherwise; the unit is the **bit**. The probabilistic background is *Measure-Theoretic Probability*, and the ergodic form of entropy is *Entropy Rates and the Shannon–McMillan–Breiman Theorem*.

## Entropy

**Definition.** For a finite random variable $X$ with distribution $p(x)$ the **Shannon entropy** is

$$
H(X)=-\sum_x p(x)\log_2 p(x),
$$

with the convention $0\log_2 0=0$. For a probability vector $p$ we write $H(p)$ for the same sum. The **binary entropy** is $H(\delta)=-\delta\log_2\delta-(1-\delta)\log_2(1-\delta)$ for $0\le\delta\le1$.

**Definition.** The **joint entropy** of $X,Y$ is $H(X,Y)=-\sum_{x,y}p(x,y)\log_2 p(x,y)$; the **conditional entropy** is $H(X\mid Y)=H(X,Y)-H(Y)$; the **relative entropy** of $p$ with respect to $q$ is

$$
D(p\|q)=\sum_x p(x)\log_2\frac{p(x)}{q(x)};
$$

and the **mutual information** is $I(X;Y)=H(X)-H(X\mid Y)=D(p_{X,Y}\|p_Xp_Y)$.

**Proposition (basic identities).** $H(X\mid Y)\ge0$, $H(X,Y)=H(X)+H(Y\mid X)=H(Y)+H(X\mid Y)$, and $I(X;Y)=H(X)+H(Y)-H(X,Y)\ge0$. Equivalently $H(X\mid Y)=H(X)$ iff $X,Y$ are independent, and $I(X;Y)=D(p_{X,Y}\|p_Xp_Y)$.

*Proof.* Nonnegativity of conditional entropy is the inequality $\log_2 t\le t-1$ applied to the conditional distributions; the chain rule is algebraic; $I(X;Y)=D(p_{X,Y}\|p_Xp_Y)$ is the definition after expanding logarithms. The inequality $D(p\|q)\ge0$ follows from the same inequality, with equality iff $p=q$.

**Theorem (data-processing inequality).** If $X-Y-Z$ is a Markov chain then

$$
I(X;Z)\le I(X;Y).
$$

In particular, a deterministic or random channel cannot increase distinguishability. The proof writes $I(X;Z)=H(X)-H(X\mid Z)$ and uses the conditional Markov property to compare the conditional laws. The inequality is the operating principle of all converse coding statements below.

## Typical sets and source coding

Fix $n$ and a source distribution $p$ on a finite alphabet. The **type** of a sequence $x^n$ is its empirical distribution $\hat p_n(a)=N(a)/n$. The sequence is **$\epsilon$-typical** if $\hat p_n$ is within $\epsilon$ of $p$ in total variation and
$$
\left|-\frac1n\log_2p(x^n)-H(p)\right|\le\epsilon .
$$

**Theorem (asymptotic equipartition).** For every $\epsilon>0$ and $n$ large, the set $T_\epsilon^{(n)}$ of $\epsilon$-typical sequences satisfies

$$
2^{-n(H(p)+\epsilon)}\le p(x^n)\le 2^{-n(H(p)-\epsilon)}\quad(x^n\in T_\epsilon^{(n)}),
$$

and
$$
(1-\epsilon)2^{n(H(p)-\epsilon)}\le |T_\epsilon^{(n)}|\le 2^{n(H(p)+\epsilon)},
$$
with $\mathbb P(X^n\in T_\epsilon^{(n)})\to1$.

**Theorem (source coding).** A memoryless source of entropy $H(p)$ can be prefix-coded at rates $R>H(p)$ with vanishing error, and no prefix code at rate $R<H(p)$ can recover the source with vanishing error. The optimum rate is $H(p)$ bits per source symbol. The converse is the asymptotic equipartition count: at rate $R$, at most $2^{nR}$ codewords are available, while the typical set has exponentially $2^{nH(p)}$ members.

A **rate–distortion** pair $(R,D)$ is achievable if there is a code with rate $R$ whose expected distortion between source and reconstruction is at most $D$; the rate–distortion function $R(D)$ is the infimum of achievable rates. For a source $p$ and a distortion measure $d$, the function is the minimisation of $I(X;Y)$ over conditional laws $p(y\mid x)$ with $\mathbb E[d(X,Y)]\le D$.

## Channels and capacity

**Definition.** A **discrete memoryless channel** is a conditional distribution $W(y\mid x)$. Its **capacity** is

$$
C=\max_{p\in\mathcal P(\mathcal X)} I(X;Y),
$$

where $X\sim p$ and $Y$ is the output through $W$. A rate $R$ is **achievable** if there are codes of length $n$ with $M_n\ge2^{nR}$ messages and maximal error probability tending to zero.

**Theorem (noisy-channel coding theorem).** For a discrete memoryless channel the capacity $C$ is the supremum of achievable rates; every $R<C$ is achievable, and every $R>C$ fails. The achievability uses a random-coding argument with typical decoding; the converse uses the Fano inequality and the data-processing inequality.

**Example.** For the binary symmetric channel with crossover probability $\delta$ the capacity is $1-H(\delta)$ bits per use; for the binary erasure channel with erasure probability $\epsilon$ it is $1-\epsilon$.

## The ternary entropy function

For the three-way error split used in the tensor-capacity articles, let $(\gamma,\alpha,\beta)$ be a probability vector with $\gamma+\alpha+\beta=1$ and $\gamma,\alpha,\beta\ge0$. Define

$$
h(\gamma,\alpha,\beta)
=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta ,
$$

the Shannon entropy of the three-way split. When one coordinate is zero it reduces to a binary entropy; the maximum is $\log_2 3$ at $\gamma=\alpha=\beta=1/3$. The counting exponent in *The Method of Types and the Counting of Errors* is this function.

## Summary

Shannon entropy $H(X)=-\sum p\log_2p$ measures the bits of a finite random variable. Joint and conditional entropy, relative entropy and mutual information satisfy the chain rule, nonnegativity and the data-processing inequality. Typical sequences have probability $2^{-n(H(p)\pm\epsilon)}$ and there are at most $2^{n(H(p)+\epsilon)}$ of them, which gives the source-coding rate $H(p)$. Channel capacity is $\max_p I(X;Y)$ and is the threshold for reliable communication. The ternary entropy $h(\gamma,\alpha,\beta)$ is the three-way specialisation used by the method of types.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H(X)$, $H(p)$ | Shannon entropy in bits |
| $H(\delta)$ | Binary entropy |
| $H(X,Y)$, $H(X\mid Y)$ | Joint and conditional entropy |
| $D(p\|q)$ | Relative entropy |
| $I(X;Y)$ | Mutual information |
| $T_\epsilon^{(n)}$ | Typical set |
| $C$ | Channel capacity |
| $R(D)$ | Rate–distortion function |
| $h(\gamma,\alpha,\beta)$ | Ternary entropy |

## Further Reading

- Claude E. Shannon, "A mathematical theory of communication", *Bell System Technical Journal* 27 (1948), 379–423 and 623–656.
- Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory* (Wiley, 2nd ed. 2006).
- Imre Csiszár and János Körner, *Information Theory: Coding Theorems for Discrete Memoryless Systems* (Academic Press, 1981).
- David J. C. MacKay, *Information Theory, Inference, and Learning Algorithms* (Cambridge University Press, 2003).
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The biquaternion instance; its Shannon layer is the classical specialization of this article, and its von Neumann and relative-entropy layer has its Part V upstream in the finite-dimensional wing.
