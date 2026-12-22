# __Biquaternion Shearer's Inequality and the Entropy Method__

## Introduction

Shearer's inequality bounds the entropy of a random vector by the sum of the entropies of its coordinates on members of a covering family of subsets. On a biquaternion register the random vector is obtained by choosing a finite Peirce or POVM measurement on each tensor factor and recording the outcomes. The entropy in Shearer's inequality is then the classical Shannon entropy of that joint outcome distribution. The entropy method applies this inequality to count combinatorial objects such as independent sets; Kahn's bound for a $d$-regular graph is the standard example. This article states and proves Shearer's inequality, makes the biquaternion measurement realization precise, derives the sum/cover bound, and states Kahn's bound with its hypotheses and equality cases. It also distinguishes Shearer's classical inequality from the strong subadditivity of *Biquaternion Entropy Inequalities*.

All entropies in this article are classical Shannon entropies of measured outcomes. The biquaternion state enters only through the probabilities $2\,\mathrm{Sc}(E_{x|x'}\tilde\rho)$ of the measurement.

The general finite-dimensional counterpart is [Shearer's Inequality on an Informational Sector](shearers-inequality-on-an-informational-sector.html).

## Shearer's Inequality

**Definition (covering family).** Let $X=(X_1,\dots,X_m)$ be a random vector and let $\mathcal F$ be a family of subsets of $\{1,\dots,m\}$. Write $X_F=(X_i)_{i\in F}$. The family $\mathcal F$ **covers** $\{1,\dots,m\}$ if every coordinate $i$ belongs to at least one $F\in\mathcal F$. It is a **$k$-fold cover** if every coordinate belongs to at least $k$ members of $\mathcal F$.

**Theorem (Shearer's inequality).** Let $\mathcal F$ be a covering family of subsets of $\{1,\dots,m\}$. Then
$$
H(X_1,\dots,X_m)\le\sum_{F\in\mathcal F}H(X_F).
$$
More generally, if each coordinate belongs to at least $k$ members of $\mathcal F$, then
$$
H(X_1,\dots,X_m)\le\frac1k\sum_{F\in\mathcal F}H(X_F).
$$

*Proof of the basic inequality.* Order the family as $F_1,\dots,F_r$ and put $U_j=\bigcup_{i\le j}F_i$. The chain rule for conditional entropy gives
$$
H(X)=H(X_{U_r})
 =\sum_{j=1}^rH\bigl(X_{F_j\setminus U_{j-1}}\mid X_{U_{j-1}}\bigr).
$$
Dropping the conditioning can only increase entropy, so each term is at most $H(X_{F_j\setminus U_{j-1}})\le H(X_{F_j})$. Since the family covers all coordinates, $U_r=\{1,\dots,m\}$, and summing gives $H(X)\le\sum_jH(X_{F_j})$.

*The $k$-fold and fractional forms.* The $k$-fold version is the standard strengthened Shearer inequality; it follows by applying the basic inequality to several copies and using submodularity, or directly from the fractional cover version. For the fractional form, a nonnegative weighting $w_F$ with $\sum_{F\ni i}w_F\ge1$ gives $H(X)\le\sum_Fw_FH(X_F)$; the $k$-fold form is the special case of equal weights $1/k$. The submodularity identity used in the proof is
$$
H(X_A)+H(X_B)-H(X_{A\cup B})-H(X_{A\cap B})
 =I(X_{A\setminus B}:X_{B\setminus A}\mid X_{A\cap B})\ge0.
$$

**Equality when the cover is a partition.** If $\mathcal F$ is a partition of $\{1,\dots,m\}$ into disjoint sets, then
$$
H(X)=\sum_{F\in\mathcal F}H(X_F)
 \iff
\text{the blocks }X_F\text{ are mutually independent}.
$$
In general the Shearer inequality is strict when the blocks share information.

**Fractional form.** If weights $w_F\ge0$ satisfy $\sum_{F\ni i}w_F\ge1$ for every coordinate $i$, then
$$
H(X)\le\sum_{F\in\mathcal F}w_FH(X_F).
$$
This is the form used in entropy-method arguments with nonuniform covering weights.

## Realization on a Biquaternion Register

Let
$$
\tilde\rho_n\in\mathbb B^{\otimes n}\cong M_{2^n}(\mathbb C)
$$
be an $n$-site biquaternion state. Choose on each site $j$ a finite measurement, hence a family of effects
$$
\{E_{x_j}^{(j)}\}_{x_j\in\mathcal A_j},\qquad
\sum_{x_j}E_{x_j}^{(j)}=e_t,
$$
and write the joint outcome probability
$$
p(x_1,\dots,x_n)
 =2^n\,\mathrm{Sc}\bigl((E_{x_1}^{(1)}\otimes\cdots\otimes E_{x_n}^{(n)})\tilde\rho_n\bigr).
$$
The random vector $X=(X_1,\dots,X_n)$ of outcomes has this law. All the type, Shearer and entropy-method statements below are statements about $X$.

**Important distinction.** The Shannon entropy $H(X)$ of the measured outcomes is not generally equal to the biquaternion von Neumann entropy $S(\tilde\rho_n)$ of the state. Equality holds when $\tilde\rho_n$ is diagonal in the product Peirce basis of the chosen projective measurement and no information is lost:
$$
\tilde\rho_n=\sum_{x_1,\dots,x_n}p(x_1,\dots,x_n)\,
 \widetilde\Pi_{\mathrm{id},\sigma(x_1)}\otimes\cdots\otimes\widetilde\Pi_{\mathrm{id},\sigma(x_n)},\qquad \sigma(0)=--,\quad \sigma(1)=++.
$$
For a noncommuting state and a fixed measurement, Shearer's inequality applies to $H(X)$ and gives a bound on measured information, not directly on $S(\tilde\rho_n)$. An inequality of Shearer type for von Neumann entropies requires an additional argument (typically strong subadditivity) and is not the same statement.

**A local example.** Suppose the state is diagonal in a product Peirce basis with classical distribution $p(x_1,\dots,x_n)$. Then the measurement outcomes reproduce $p$ exactly, and Shearer's inequality becomes a classical inequality for the register's diagonal distribution. In particular, for a Markov chain on the register, the entropy rate bound $H(X_1,\dots,X_n)\le H(X_1)+H(X_2|X_1)+\cdots$ is an instance of the chain rule rather than Shearer.

## Independent-Set Counting and the Entropy Method

**The coloring/independent-set setup.** Let $G=(V,E)$ be a finite graph on $n$ vertices. An **independent set** is a subset $I\subseteq V$ containing no edge of $G$. Let $i(G)$ be the number of independent sets. We apply Shearer to the indicator vector $X_v=\mathbf 1_{\{v\in I\}}$ of a uniformly random independent set $I$:
$$
H(X)=\log_2i(G).
$$

**Kahn's bound.** Let $G$ be a $d$-regular graph on $n$ vertices with $d\ge1$. Then
$$
i(G)\le\bigl(2^{d+1}-1\bigr)^{n/(2d)}.
$$
The bound is equality for a disjoint union of complete bipartite graphs $K_{d,d}$ (and in particular for $d=1$, where $G$ is a disjoint union of edges and $i(G)=3^{n/2}$).

**Sketch of the entropy-method proof.** For each vertex $v$, let $N(v)$ be its open neighborhood of size $d$, and let $N[v]=\{v\}\cup N(v)$ be its closed neighborhood of size $d+1$. In a $d$-regular graph each vertex belongs to $d+1$ closed neighborhoods, so Shearer in its $k$-fold form with $k=d+1$ gives
$$
H(X)\le\frac1{d+1}\sum_{v\in V}H\bigl(X_{N[v]}\bigr).
$$
For an independent set, the restriction of $X$ to $N[v]$ has at most $2^d+1$ possible values: if $v$ is in the set, all its $d$ neighbors are excluded (one configuration); if $v$ is not in the set, the neighbors may form any subset (at most $2^d$ configurations). Hence
$$
H(X_{N[v]})\le\log_2(2^d+1),
$$
and
$$
\log_2i(G)=H(X)\le\frac{n}{d+1}\log_2(2^d+1).
$$
This is a valid Shearer bound, but it is slightly weaker than Kahn's sharp constant. Kahn's sharp bound uses a refinement of the covering weights together with entropy submodularity; the resulting bound is
$$
\log_2i(G)\le\frac{n}{2d}\log_2(2^{d+1}-1).
$$
The equality case is $G=K_{d,d}$ (or a disjoint union of copies), where $i(K_{d,d})=2^{d+1}-1$ and the exponent is $n/(2d)=1$ for one copy.

**Graph/covering hypotheses.** The statement is for finite $d$-regular graphs with $d\ge1$; no planarity, bipartiteness or expansion hypothesis is needed. The bound is sometimes stated for bipartite $d$-regular graphs, where the sharp fractional cover is easiest; the general $d$-regular form follows by the entropy method under the same regularity hypothesis. The entropy family must cover every vertex coordinate; sets with zero coverage would leave a free bit and violate Shearer.

## Worked Checks

1. **A covering family.** Let $m=3$ and $\mathcal F=\{\{1,2\},\{2,3\}\}$. Every coordinate is covered. Shearer gives
   $$
   H(X_1,X_2,X_3)\le H(X_1,X_2)+H(X_2,X_3).
   $$
   Indeed the difference between the right and left sides is $H(X_2)+I(X_1:X_3\mid X_2)\ge0$.
2. **Equality on a partition.** Let $\mathcal F=\{\{1,2\},\{3,4\}\}$ and suppose the pairs $(X_1,X_2)$ and $(X_3,X_4)$ are independent. Then
   $$
   H(X_1,X_2,X_3,X_4)=H(X_1,X_2)+H(X_3,X_4),
   $$
   so Shearer is an equality.
3. **A $k$-fold cover.** On the cycle $C_4$ with vertices $1,2,3,4$ and closed neighborhoods $N[1]=\{1,2,4\}$, $N[2]=\{1,2,3\}$, $N[3]=\{2,3,4\}$, $N[4]=\{1,3,4\}$, each vertex lies in $3$ of the sets. For the independent-set indicator vector, each $X_{N[v]}$ has at most $5=2^2+1$ values, so
   $$
   H(X)\le\frac{4}{3}\log_2 5\approx3.0959\text{ bits},
   \qquad
   i(C_4)\le2^{3.0959}\approx8.550,
   $$
   hence $i(C_4)\le8$; the exact value is $7$, so the bound is valid but not tight at this small size.
4. **Kahn equality.** For $G=K_{2,2}=C_4$, $d=2$ and $n=4$. The formula gives
   $$
   i(C_4)\le(2^3-1)^{4/4}=7,
   $$
   and the exact number of independent sets of $C_4$ is $7$: the empty set, four singletons, and two opposite pairs. Thus equality holds.
5. **Kahn at $d=1$.** For two disjoint edges, $n=4$, $d=1$: $i(G)=3^2=9$ and the formula gives $(2^2-1)^{4/2}=9$.
6. **Local-degree bound.** The entropy-method bound is determined by local degrees $d$ and the number $n$ of coordinates through the exponent $n/(2d)$; for fixed $d$ it is exponential in $n$, and for growing $d$ the base $2^{d+1}-1$ grows exponentially while the exponent $n/(2d)$ shrinks.

## Shearer versus Strong Subadditivity

Shearer's inequality is a classical inequality for a joint random vector:
$$
H(A,B,C)\le H(A,B)+H(B,C)
\quad\text{or}\quad
H(X)\le\sum_{F}H(X_F)
$$
on a covering family. Strong subadditivity for a biquaternion (or matrix) state is the different inequality
$$
S(AB)+S(BC)\ge S(ABC)+S(B),
$$
where $S$ is the von Neumann entropy. For a diagonal state and a Peirce measurement, the two reduce to the same classical inequality; for a noncommuting state, strong subadditivity is the state statement and Shearer's measured inequality is weaker. Neither is a substitute for the other:
- Shearer controls classical measured entropies on overlapping coordinate families.
- Strong subadditivity controls von Neumann entropies and implies monotonicity under partial trace and strong subadditivity of conditional entropies.
An analogue of Shearer can be derived for commuting or selected measurements, but a general Shearer-type inequality for entropies is not automatically implied by the classical one and is not asserted here.

## Summary

| item | statement | note |
| --- | --- | --- |
| Shearer inequality | $H(X)\le\sum_{F\in\mathcal F}H(X_F)$ | $\mathcal F$ covers all coordinates |
| $k$-fold form | $H(X)\le\frac1k\sum_FH(X_F)$ | each coordinate in at least $k$ sets |
| fractional form | $H(X)\le\sum_Fw_FH(X_F)$ | $\sum_{F\ni i}w_F\ge1$ |
| biquaternion realization | outcome vector $X$ from fixed local measurements | classical $H(X)$, not $S(\tilde\rho_n)$ in general |
| Kahn bound | $i(G)\le(2^{d+1}-1)^{n/(2d)}$ | $d$-regular graph, $d\ge1$ |
| equality | disjoint unions of $K_{d,d}$ | $i(K_{d,d})=2^{d+1}-1$ |
| entropy comparison | strong subadditivity $S(AB)+S(BC)\ge S(ABC)+S(B)$ | different inequality |

## Further Reading

- [Shearer's Inequality and the Entropy Method](shearers-inequality-and-the-entropy-method.html). The general Part III article.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). Strong subadditivity and the cut bound.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). Tensor factors and partial trace.
- [Biquaternion Description Length and Prefix Codes](biquaternion-description-length-and-prefix-codes.html). Entropy and counting for binary Peirce outcomes.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The general finite-dimensional upstream.
