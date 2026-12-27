# __The Unit Circle $S^{1}$__

## Introduction

The unit circle $S^{1}=\{x\in\mathbb{R}^{2}:x_{1}^{2}+x_{2}^{2}=1\}$ is a compact connected one-dimensional manifold and a Lie group; it is the boundary of the closed disc and the one-point compactification of the line, and the double cover $S^{1}\to\mathbb{RP}^{1}$ is the one-dimensional cover. This article treats $S^{1}$ as a manifold and a group, its topology and its parametrisation. The ambient space is *The Euclidean Plane*; the topology is *The Topology of $\mathbb{R}^{n}$*; the compactifications are *The Compactifications of $\mathbb{R}^{n}$*; the double cover is *The Double Cover $S^{1}\to\mathbb{RP}^{1}$*.

## The Circle as a Manifold

**Definition.** The **unit circle** in $\mathbb{R}^{2}$ is
$$
S^{1}=\{x=(x_{1},x_{2})\in\mathbb{R}^{2}:x_{1}^{2}+x_{2}^{2}=1\};
$$
it is a compact smooth $1$-manifold without boundary, the boundary of the closed unit disc $D^{2}$.

**The charts and the parametrisation.** The stereographic projections from $(0,1)$ and from $(0,-1)$ give two charts $S^{1}\setminus\{p\}\to\mathbb{R}$; the parametrisation
$$
\theta\mapsto(\cos\theta,\sin\theta),\qquad \theta\in\mathbb{R},
$$
is a local diffeomorphism and a covering map with deck group $2\pi\mathbb{Z}$; the arc length is $d\theta$.

**The Euler characteristic and the length.** $S^{1}=e^{0}\cup e^{1}$, so $\chi(S^{1})=0$; the length is $2\pi$ and the area of the disc it bounds is $\pi$.

**The topology.** $\pi_{1}(S^{1})=\mathbb{Z}$ (the degree, the winding number), $\pi_{k}(S^{1})=0$ for $k\ge2$; $H_{0}(S^{1})=H_{1}(S^{1})=\mathbb{Z}$; the universal cover is $\mathbb{R}\to S^{1}$, $\theta\mapsto e^{i\theta}$; the loop space has components indexed by the degree.

**The projective line.** The quotient of $S^{1}$ by the antipodal map $x\mapsto-x$ is $\mathbb{RP}^{1}$, again a circle; $S^{1}\to\mathbb{RP}^{1}$ is the double cover of *The Double Cover $S^{1}\to\mathbb{RP}^{1}$*, and $\mathbb{RP}^{1}\cong S^{1}$ as manifolds.

## The Circle as a Group

**The circle group.** Identifying $S^{1}\subset\mathbb{C}$ with the unit complex numbers, the multiplication $(\cos\theta+i\sin\theta)(\cos\theta_{\mathrm{pha}}+i\sin\theta_{\mathrm{pha}})=\cos(\theta+\theta_{\mathrm{pha}})+i\sin(\theta+\theta_{\mathrm{pha}})$ makes $S^{1}$ a compact abelian Lie group of dimension $1$, with the inverse given by conjugation. It is $\mathrm{SO}(2)$, the rotations of the Euclidean plane acting simply transitively on $S^{1}$ (*The Euclidean Plane*).

**The characters and the Fourier modes.** The characters of $S^{1}$ are $e^{in\theta}$, $n\in\mathbb{Z}$; the Fourier expansion on $S^{1}$ is the periodic case of *Fourier Analysis on Euclidean Spaces*.

**The compactification.** The one-point compactification of $\mathbb{R}$ is $S^{1}$ (*The Compactifications of $\mathbb{R}^{n}$* at $n=1$): the two ends of the line meet at the point at infinity.

**Summary.** $S^{1}\subset\mathbb{R}^{2}$ is the compact connected $1$-manifold with $\pi_{1}=\mathbb{Z}$, the circle group $\mathrm{SO}(2)$, the universal cover $\mathbb{R}\to S^{1}$, and the double cover $S^{1}\to\mathbb{RP}^{1}\cong S^{1}$; it is the one-point compactification of $\mathbb{R}$.
