# __The Quaternionic Sesquilinear Product__

## Introduction

The fourth product of the complex four-dimensional space reads the first factor through the quaternion conjugation ${}^{\natural}$ and the second through the Hermitian conjugation ${}^{*}$:

$$
\tilde Q_1^{\natural}\tilde Q_2^{*}.
$$

It is the plain product of *The Plain Product* with ${}^{\natural}$ in the first slot and ${}^{*}$ in the second. It is conjugate-linear in the second argument and linear in the first. The space is *The Complex Four-Dimensional Space*, the conjugations are defined in *The Four Conjugations*, and the comparison with the other three products is *The Relations of the Four Products*.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=\sum_{\mu,\nu}\varepsilon_\mu Q_{1\mu}\,\overline{Q_{2\nu}}\,\varepsilon_\nu\,e_\mu e_\nu ,
\qquad \varepsilon=(1,-1,-1,-1),
$$

where $e_\mu e_\nu$ is the plain product of the basis elements.

The two insertions act on the two factors: ${}^{\natural}$ negates the vector coefficients of the first factor, ${}^{*}$ conjugates the coefficients of the second and negates its vector coefficients. The product is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second.

**The sixteen-entry table.** The rows and the columns carry the signs of the two conjugations: the three vector rows and the three vector columns are negated with respect to the plain table.

| $\cdot$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $-\vec e_x$ | $-\vec e_y$ | $-\vec e_z$ |
| $\vec e_x$ | $-\vec e_x$ | $-e_t$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $-\vec e_y$ | $-\vec e_z$ | $-e_t$ | $\vec e_x$ |
| $\vec e_z$ | $-\vec e_z$ | $\vec e_y$ | $-\vec e_x$ | $-e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_1^{\natural}=Q_{1t}e_t-\vec Q_1$ and $\tilde Q_2^{*}=\overline{Q_{2t}}e_t-\overline{\vec Q_2}$, and apply the scalar–vector form of the plain product:

$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=(Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2}))\,e_t
-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\vec Q_1+\vec Q_1\times\overline{\vec Q_2}.
$$

Its scalar part is the Krein form

$$
\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}
=Q_{1t}\overline{Q_{2t}}-Q_{1x}\overline{Q_{2x}}-Q_{1y}\overline{Q_{2y}}-Q_{1z}\overline{Q_{2z}},
$$

of inertia $(1,3)$.

## Properties

- **Linear in the first argument, conjugate-linear in the second.**
- **No unit.** Neither $\tilde Q_1^{\natural}e_t=\tilde Q_1^{\natural}$ nor $e_t^{\natural}\tilde Q_2^{*}=\tilde Q_2^{*}$ returns its argument, so $e_t$ is no identity on either side.
- **Not associative.**
- **Not the derived operation.** It is a multiplication of a sesqualgebra over $\mathbb{C}$, but not the derived operation $\tilde Q_1\tilde Q_2^{*}$ of the algebra with its involution: the extra ${}^{\natural}$ in the first slot removes the right unit.

The full property table, the left multiplications and the annihilators of this product are in *The Relations of the Four Products*.

## Summary

- The quaternionic sesquilinear product is $\tilde Q_1^{\natural}\tilde Q_2^{*}$: the plain product with ${}^{\natural}$ in the first slot and ${}^{*}$ in the second.
- It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second, with table the plain table with the three vector rows and the three vector columns negated.
- Its scalar part is the Krein form $\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}$.
- It has no unit on either side.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | the quaternionic sesquilinear product |
| $\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}$ | its scalar part, the Krein form |
| $\varepsilon=(1,-1,-1,-1)$ | the signs of the two conjugations |

## Further Reading

- [The Plain Product](introduction-to-the-algebra-of-biquaternions.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{\natural}$ and ${}^{*}$.
- [The Quaternionic Product](the-quaternionic-product.html) and [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html), for the two products with one insertion.
- [The Relations of the Four Products](the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html), for the comparison and the property table.
