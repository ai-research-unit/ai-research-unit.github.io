# __Distance Changes Forced by Probes__

## Introduction

Inside the compression argument of *Modular Spectral Flats and Cube-Exclusion Acceleration*, a network of gates is shortened by replacing wires and rerouting permutations. Probes force changes in the proposed distances when the excess of a convex potential is positive. This article states the probe theorem of Section 12 and its use in the routing and compression estimates. The surrounding compression is in *The Modular Two-Error Bound and Cube-Exclusion Compression*.

## The probe theorem

Let a modular $k$-flat exist and a modular $(k+1)$-flat not exist. Work in the box and on the $g^{-2}$ grid of Section 12, with parameters $W,n,N,t,T_0>0$ and $M$ sufficiently large. For a signed tile pair $\imath$ put $v_{\imath}=(x_{\imath}-M)_+$, and define the convex potential

$$
f(x)=c_0\|x\|^2+\frac{W^{-4}}{nN}\sum_{\imath\ \mathrm{signed}}(v_{\imath}/T_0)^2,
$$

where $c_0>0$ is rational and small enough that the first term is at most $W^{-4}$ throughout the box. For fixed rational $0<s\le1$ put

$$
j(s)=W^{-2}\min(s^{-1},t^{-8}),
$$

For $0<s\le1$ the excess is $f(x)-j(s)$; at $s=1$ take the larger of $f(x)-j(1)$ and the mean data distance minus one. For a record $x$ and a competing grid array $x'$, the Bregman divergence is

$$
D_f(x',x)=f(x')-f(x)-\langle\nabla f(x),x'-x\rangle .
$$

**Theorem 12.1 (distance changes forced by probes).** On the $g^{-2}$ grid one can select probes with total padding term $P$ such that, along every core-consistent sequence of grid arrays whose excess has a strictly positive lower limit, and for every sequence $x'$ consistent with those probes,

$$
\liminf_{g\to\infty}\bigl(2s\,D_f(x',x)-P\bigr)>0 .
$$

The gradient uses the normalized inner product of the box. Selection takes $O(n\operatorname{polylog} g)$ advised operations on $O(g)$-bit words.

## Use in the compression

The strict inequality says that a positive excess at the proposed distances persists under every consistent array: the probes force a change in the distances rather than merely testing them. Section 13 converts this margin into a decrease of the route-length potential used in the tagged-routing estimate, proving one layer of tagged routing (Lemma 13.1). Iterating the argument gives Lemma 14.1 (descent to a smaller trivalent stage), and hence the compressed description in Theorem 9.1.

## Summary

The probe theorem selects probes with total padding $P$ so that, whenever the excess of the convex potential $f$ has a strictly positive limit, every consistent array $x'$ satisfies $\liminf(2sD_f(x',x)-P)>0$. The Bregman divergence is the change of $f$ beyond its linear approximation. This margin is the metric input to the tagged-routing estimate, its iteration, and the cube-exclusion compression.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $f(x)$ | Convex box potential |
| $j(s)$ | Excess threshold |
| $D_f(x',x)$ | Bregman divergence of $f$ |
| $P$ | Total padding term of selected probes |
| signed tile pair | Pair $\imath$ entering the definition of $v_{\imath}$ |
| Theorem 12.1 | Distance changes forced by probes |

## Further Reading

- The corpus articles *Modular Spectral Flats and Cube-Exclusion Acceleration* and *The Modular Two-Error Bound and Cube-Exclusion Compression*.
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
