# __The Plain Sesquilinear Product__

## Introduction

The third product of the complex four-dimensional space leaves the first factor alone and reads the second through the Hermitian conjugation ${}^{*}$:

$$
\tilde Q_1\tilde Q_2^{*}.
$$

It is the plain product of *The Plain Product* with ${}^{*}$ inserted in the second slot. It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second. The space is *The Complex Four-Dimensional Space*, the conjugation ${}^{*}$ is defined in *The Four Conjugations*, and the comparison with the other three products is *The Relations of the Four Products*.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1\tilde Q_2^{*}=\sum_{\mu,\nu}Q_{1\mu}\overline{Q_{2\nu}}\,\varepsilon_\nu\,e_\mu e_\nu ,
$$

where $e_\mu e_\nu$ is the plain product of the basis elements and $\varepsilon=(1,-1,-1,-1)$.

The second factor is read through ${}^{*}$: its coefficients are conjugated and its three vector coefficients change sign. The product is $\mathbb{C}$-linear in $\tilde Q_1$ and $\mathbb{C}$-antilinear in $\tilde Q_2$.

**The sixteen-entry table.** Each column is indexed by the second factor; the three vector columns are the negated columns of the plain table.

| $\cdot$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $-\vec e_x$ | $-\vec e_y$ | $-\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $e_t$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $\vec e_z$ | $e_t$ | $-\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_2^{*}=\overline{Q_{2t}}e_t-\overline{\vec Q_2}$ and apply the scalar–vector form of the plain product:

$$
\tilde Q_1\tilde Q_2^{*}=(Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2}))\,e_t
-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1-\vec Q_1\times\overline{\vec Q_2}.
$$

The scalar part is the Hermitian form

$$
\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}.
$$

It is the derived operation $\tilde Q_1\star\tilde Q_2=\tilde Q_1\tilde Q_2^{*}$ of the algebra with its conjugate-linear involution, the standard example of the associated sesqualgebra.

## Properties

- **Sesquilinear.** The product is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second.
- **Right unit.** $\tilde Q_1 e_t^{*}=\tilde Q_1$, so $e_t$ is a right identity. It is not a left identity: $e_t\tilde Q_2^{*}=\tilde Q_2^{*}\neq\tilde Q_2$ in general.
- **Not associative.** For instance $(\vec e_x\vec e_y^{*})\vec e_y^{*}=-\vec e_x$ while $\vec e_x(\vec e_y\vec e_y^{*})^{*}=\vec e_x$, so the two sides differ.
- **Not the multiplication of a bilinear algebra.** Being conjugate-linear in the second argument it is not $\mathbb{C}$-bilinear; it is the multiplication of a sesqualgebra over $\mathbb{C}$ with the right unit.

The full property table, the left multiplications and the annihilators of this product are in *The Relations of the Four Products*.

## Summary

- The plain sesquilinear product is $\tilde Q_1\tilde Q_2^{*}$: the plain product with the Hermitian conjugation in the second slot.
- It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second, with table the plain table with the three vector columns negated.
- Its scalar part is the Hermitian form $\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}$.
- It has $e_t$ as a right unit, is not associative, and has no left unit.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1\tilde Q_2^{*}$ | the plain sesquilinear product |
| $\bar Q_{2\mu}$ | the conjugate of a coefficient |
| $\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}$ | its scalar part, the Hermitian form |

## Further Reading

- [The Plain Product](introduction-to-the-algebra-of-biquaternions.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{*}$.
- [The Quaternionic Product](the-quaternionic-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the two products with ${}^{\natural}$.
- [The Relations of the Four Products](the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html), for the comparison and the property table.
