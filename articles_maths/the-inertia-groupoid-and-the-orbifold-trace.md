# __The Inertia Groupoid and the Orbifold Trace__

## Introduction

Two objects are hidden in the phrase "the quotient of a space by a group": the set of orbits, and the group of symmetries that each orbit carries. The set of orbits is the coarse quotient, a space; the orbits with their stabilisers are the quotient stack, a groupoid. A function on the coarse quotient knows nothing of a point fixed by a nontrivial element, while the trace of an operator on the equivariant space knows the fixed points and weights them by the size of their stabiliser. The difference is exactly the difference between counting orbits and computing a trace.

This article states that difference precisely for a finite group acting on a set, which is the discrete model of the manuscript's Chapter 8, *Periodic Orbits and Fixed Points*, and of its appendix on topological stacks. The central object is the **inertia groupoid**, the groupoid of pairs (point, symmetry of the point); its components are the fixed-point sets of the conjugacy classes. Two formulas come out: Burnside's lemma, which is the case of the identity operator, and the orbifold trace formula, which is the case of an operator commuting with the action and which is the discrete form of the geometric side of a trace formula. The closed orbits of a flow appear as the fixed points of its time-$T$ map, so the same two formulas govern the periodic orbits of a dynamical system, which is why one vocabulary serves both the arithmetic and the dynamical side of the manuscript.

## The Quotient Stack

**Definition.** Let $G$ be a group acting on a set $X$. The **action groupoid** $X/\!/G$ has objects the points of $X$, a morphism $x\to y$ for each $g\in G$ with $gx=y$, and composition induced by the multiplication of $G$. The **quotient stack** $[X/G]$ is the stack presented by this groupoid: its points are the orbits, and the automorphism group of the point represented by $x$ is the stabiliser
$$
G_x=\{g\in G: gx=x\}.
$$

**Remark (the two quotients).** The coarse quotient $X/G$ is the set of orbits with the quotient topology. The stack $[X/G]$ is the same set of orbits together with the stabiliser at each orbit, and a map out of the stack is a $G$-equivariant map out of $X$, while a map out of the coarse quotient is only a function constant on orbits. For a free action the two agree; for an action with fixed points they do not, and the disagreement is measurable: the stack carries more information, and the trace formulas below read it.

**Definition (inertia).** The **inertia groupoid** of the action is
$$
\Lambda[X/G]=\coprod_{[g]\in G/\!\sim}\bigl[X^{g}/C(g)\bigr],
$$
the disjoint union over the conjugacy classes of $G$ of the quotient of the fixed-point set $X^{g}=\{x: gx=x\}$ by the centraliser $C(g)=\{h: hg=gh\}$.

**Proposition (the components are the fixed points).** An object of $\Lambda[X/G]$ is a pair $(x,g)$ with $gx=x$; the groupoid is the disjoint union over conjugacy classes, and its component over $[g]$ is the quotient of the fixed-point set of $g$ by the centraliser of $g$.

**Proof.** A morphism $(x,g)\to(x',g')$ in the inertia groupoid is an arrow $h$ with $hx=x'$ and $hg= g'h$; conjugating $g$ by $h$ shows that the class of $g$ is an invariant of the component, and conversely every $h\in C(g)$ with $hx=x$ gives an endomorphism. So the components are indexed by conjugacy classes, and the component of $[g]$ is $X^{g}$ modulo $C(g)$.

## Burnside's Lemma

**Theorem (Burnside).** For a finite group $G$ acting on a finite set $X$,
$$
\boxed{\;\lvert X/G\rvert=\frac{1}{\lvert G\rvert}\sum_{g\in G}\lvert X^{g}\rvert=\sum_{[g]}\frac{\lvert X^{g}\rvert}{\lvert C(g)\rvert}.\;}
$$

**Proof.** Count the pairs $(g,x)$ with $gx=x$. Counting by $g$ gives $\sum_g\lvert X^g\rvert$; counting by $x$ gives $\sum_x\lvert G_x\rvert=\sum_x\lvert G\rvert/\lvert Gx\rvert=\lvert G\rvert\sum_{x}\lvert Gx\rvert^{-1}=\lvert G\rvert\lvert X/G\rvert$, because each orbit of size $d$ contributes $d$ points each with $1/d$. Dividing by $\lvert G\rvert$ gives the first equality; grouping by conjugacy classes, whose sizes sum to $\lvert G\rvert$, gives the second.

**Remark (the stack reading).** The right-hand side is an integral over the inertia groupoid: the component over $[g]$ is weighted by $1/\lvert C(g)\rvert$, which is the reciprocal of the size of the automorphism group of a generic point of that component. Burnside's lemma is therefore the statement that the number of points of the coarse quotient is the "stacky count" of the inertia.

## The Orbifold Trace

**Theorem (the orbifold trace formula).** Let $G$ be a finite group acting on a finite set $X$, let $T$ be an endomorphism of the vector space $\mathbb{C}[X]$ with kernel $k$, so that $(Tf)(x)=\sum_{y}k(x,y)f(y)$, and suppose $T$ commutes with the action of $G$. Then
$$
\boxed{\;\operatorname{Tr}_{\mathbb{C}[X]^{G}}(T)=\frac{1}{\lvert G\rvert}\sum_{g\in G}\operatorname{Tr}(gT)=\sum_{[g]}\frac{1}{\lvert C(g)\rvert}\operatorname{Tr}(gT)=\frac{1}{\lvert G\rvert}\sum_{g\in G}\sum_{x\in X}k(g^{-1}x,x).\;}
$$

**Proof.** Let $P=\frac{1}{\lvert G\rvert}\sum_g g$ be the projector onto the invariants. Since $T$ commutes with $G$, $PT=TPT$ and $P^2=P$; then $\operatorname{Tr}(PT)=\operatorname{Tr}(PTP)=\operatorname{Tr}(TP)$, and $\operatorname{Tr}(PT)$ is the trace of $T$ on the image of $P$, which is $\mathbb{C}[X]^{G}$. This gives the first equality. The second groups the sum by conjugacy classes, using that $\operatorname{Tr}(hgh^{-1}T)=\operatorname{Tr}(g\,h^{-1}Th)=\operatorname{Tr}(gT)$ when $T$ commutes with $h$. For the third, $(gT)_{xy}=k(g^{-1}x,y)$, so $\operatorname{Tr}(gT)=\sum_xk(g^{-1}x,x)$.

**Corollary (Burnside is the identity operator).** For $T=\mathrm{id}$, $k(x,y)=\delta_{xy}$ and $\operatorname{Tr}(g\,\mathrm{id})=\lvert X^{g}\rvert$, so the formula reduces to Burnside's lemma.

**Remark (where the fixed points enter).** The double sum $\sum_g\sum_xk(g^{-1}x,x)$ is supported on the pairs with $g^{-1}x=x$ only when the kernel is diagonal; for a general kernel the off-diagonal terms contribute, and the localisation onto the fixed-point sets is a limit, not an identity. This is precisely the reason the manuscript's §12.1 and §12.2 smoothen the kernel along the diagonal and then apply Lebesgue differentiation: the fixed-point contribution is the limit of the diagonal averages, and the off-diagonal part is what has to be shown to vanish. In the discrete formula above the corresponding statement is exact, because the set is finite and every sum converges.

## Periodic Orbits as Fixed Points

**Proposition (closed orbits of a flow).** Let $\mathrm{Fl}_t$ be a flow on a manifold $M$ and let $\Sigma\subset M$ be a transversal at a point of a closed orbit of period $T$. Then the first return map of the flow to $\Sigma$ is the restriction of $\mathrm{Fl}_T$ to a neighbourhood of the intersection, and the closed orbits of period $T$ correspond to the fixed points of $\mathrm{Fl}_T$ up to the translation along the orbit.

**Proof.** If $\mathrm{Fl}_T(x)=x$ then the orbit of $x$ is closed of period dividing $T$. Conversely, a closed orbit of period $T$ returns to its starting point at time $T$, so the point is fixed by $\mathrm{Fl}_T$; the ambiguity is the choice of the point on the orbit, which is the action of the one-parameter group, and the transversal removes it by choosing one point per orbit.

**Remark (the same formula on both sides).** The fixed points of $\mathrm{Fl}_T$ are the objects of the inertia groupoid of the action of $\mathbb{R}$ on $M$ given by the flow — the groupoid whose morphisms are $(x,t)$ with $\mathrm{Fl}_t(x)=x$ — and the trace formula for the flow is the continuous analogue of the theorem above: a sum over the group of times of a kernel evaluated along the graph of the time, which localises on the closed orbits. This is the structural identity behind the Selberg trace formula and behind the geometric side of the manuscript's Chapter 12: the "orbital integrals" are the integrals of the kernel over the fixed-point sets of the group elements, and the "periodic orbits" are the components of the inertia.

## Worked Example and Numerics

**Example (a swap).** Let $G=\mathbb{Z}/2$ act on $X=\{a,b\}$ by the swap $s$. Then $X^{e}=X$ and $X^{s}=\varnothing$, so Burnside gives $\lvert X/G\rvert=(2+0)/2=1$, the correct number of orbits.

**Example (the orbifold trace).** With the same action, let $T$ be the swap operator, which commutes with $G$. The invariants are spanned by $a+b$, and $T(a+b)=a+b$, so the trace on the invariants is $1$. The formula gives $\frac12\bigl(\operatorname{Tr}(T)+\operatorname{Tr}(sT)\bigr)=\frac12(0+2)=1$.

**Example (Burnside on symmetric groups).** For $S_3$ acting on three points, the fixed-point counts are $3$ for the identity, $1$ for each of the three transpositions and $0$ for each of the two three-cycles, summing to $6$; divided by $\lvert S_3\rvert=6$ this is $1$, the number of orbits. For $S_4$ on four points the counts are $4$, $2$ for each of the six transpositions, $1$ for each of the eight three-cycles, $0$ for each of the six four-cycles and $4$ for each of the three double transpositions, summing to $24$; divided by $24$ this is $1$. For $\mathbb{Z}/4$ acting on four points by translation the sum is $4$ and the quotient has one orbit; for $\mathbb{Z}/6$ on six points the sum is $6$ and again one orbit. All the computations reproduce the orbit counts exactly.

## Failures

**An infinite group needs a measure, not a sum.** For $G$ infinite and discrete, $\sum_{g}\operatorname{Tr}(gT)$ diverges, and the correct statement replaces the average over $G$ by an integral over a fundamental domain, or by a sum over the conjugacy classes that meet the support of the kernel. This is why the geometric side of a trace formula over a number field is a sum over the closed orbits with finite stabiliser and not over the whole group.

**A continuous stabiliser needs a volume.** When $G_x$ is a compact continuous group, the weight $1/\lvert C(g)\rvert$ becomes $1/\operatorname{vol}(C(g))$ for a fixed Haar measure, and the measure must be normalised compatibly on the orbit and on the stabiliser. A wrong normalisation is a wrong constant in the trace formula, not a wrong shape, which is the kind of error that survives a dimensional check.

**The coarse quotient forgets the stabiliser.** For $\mathbb{Z}/2$ acting trivially on a point, the coarse quotient is a point, with one point, while the stack has a point with automorphism group $\mathbb{Z}/2$ and the inertia has two components. A formula that counts conjugacy classes gives $2$ where a formula that counts orbits gives $1$; both are correct for their own question, and using the wrong one is the standard error of the subject.

**The trace formula needs the commutation.** The identity $\operatorname{Tr}(PT)=\operatorname{Tr}(T|_{\mathbb{C}[X]^{G}})$ requires $T$ to commute with $G$. Without it, $\operatorname{Tr}(PT)$ is the trace of the composition, which is not the trace of $T$ on any invariant subspace. A numerical instance: for $G=\mathbb{Z}/2$ swapping $a,b$ and $T=\operatorname{diag}(3,5)$, the formula gives $(3+5)/2=4$, while $T$ does not preserve the invariants at all.

## Summary

The quotient stack of an action remembers the stabilisers that the coarse quotient forgets, and its inertia groupoid is the disjoint union over conjugacy classes of the fixed-point sets modulo centralisers. Burnside's lemma counts orbits as the average of the fixed-point counts, which is the integral over the inertia; the orbifold trace formula computes the trace of a commuting operator as the same average of the traces of $gT$, which localises on the fixed points when the kernel is diagonal and otherwise requires the diagonal smoothing of the manuscript's §12.1–§12.2. Closed orbits of a flow are fixed points of the time-$T$ map, so the same formulas govern periodic orbits, and the geometric side of a trace formula is the continuous form of the orbifold trace. The failures are the infinite group without a fundamental domain, the continuous stabiliser without a volume, the coarse quotient without stabilisers, and the operator that does not commute.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $X/\!/G$, $[X/G]$ | The action groupoid and the quotient stack |
| $G_x$ | The stabiliser of $x$ |
| $X^{g}$ | The fixed-point set of $g$ |
| $C(g)$ | The centraliser of $g$ |
| $\Lambda[X/G]$ | The inertia groupoid, $\coprod_{[g]}[X^{g}/C(g)]$ |
| $P$ | The projector $\frac{1}{\lvert G\rvert}\sum_g g$ onto the invariants |
| $k(x,y)$ | The kernel of the operator $T$ |
| $\mathrm{Fl}_t$ | The flow whose closed orbits are the fixed points of $\mathrm{Fl}_T$ |

## Further Reading

- William Burnside, *Theory of Groups of Finite Order* (Cambridge, 1897), for the orbit-counting lemma.
- Michael Atiyah and Graeme Segal, *On equivariant Euler characteristics* (Journal of Geometry and Physics, 1989), for the orbifold and inertia-point of view.
- Kai Behrend and Barbara Fantechi, *The intrinsic normal cone* (Inventiones Mathematicae, 1997), and Angelo Vistoli, *Grothendieck topologies, fibered categories and descent theory* (in *Fundamental Algebraic Geometry*, American Mathematical Society, 2005), for stacks and their inertia.
- Marklof, *Selberg's trace formula: an introduction* (in *Hyperbolic Geometry and Applications in Quantum Chaos and Cosmology*, Cambridge, 2012), for the closed-orbit side of a trace formula.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), Chapter 8 for periodic orbits and fixed points, §12.1–§12.2 for the smoothing along the diagonal, and the appendix on topological stacks.
