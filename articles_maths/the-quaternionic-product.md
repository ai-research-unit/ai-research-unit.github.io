# __The Quaternionic Product__

## Introduction

The second product of the complex four-dimensional space reads the first factor through the quaternion conjugation ${}^{\natural}$ and the second factor as it stands:

$$
\tilde Q_1^{\natural}\tilde Q_2 .
$$

It is the plain product of *The Plain Product* with ${}^{\natural}$ inserted in the first slot. The space is *The Complex Four-Dimensional Space*, the conjugation ${}^{\natural}$ is defined in *The Four Conjugations*, and the comparison with the other three products is *The Relations of the Four Products*.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1^{\natural}\tilde Q_2=\Bigl(\sum_{\mu}Q_{1\mu}e_\mu\Bigr)^{\natural}\tilde Q_2=\sum_{\mu,\nu}\varepsilon_\mu Q_{1\mu}Q_{2\nu}\,e_\mu e_\nu ,
\qquad \varepsilon=(1,-1,-1,-1),
$$

where $e_\mu e_\nu$ is the plain product of the two basis elements.

The factor ${}^{\natural}$ multiplies the three vector coefficients of the first factor by $-1$ and leaves its scalar coefficient alone; the second factor is untouched. The product is $\mathbb{C}$-bilinear in both arguments, because ${}^{\natural}$ is $\mathbb{C}$-linear.

**The sixteen-entry table.** Each row is indexed by the first factor; the three vector rows are the negated rows of the plain table.

| $\cdot$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $-\vec e_x$ | $e_t$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $-\vec e_y$ | $\vec e_z$ | $e_t$ | $-\vec e_x$ |
| $\vec e_z$ | $-\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_1^{\natural}=Q_{1t}e_t-\vec Q_1$ and apply the scalar–vector form of the plain product:

$$
\tilde Q_1^{\natural}\tilde Q_2=(Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2))\,e_t+Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2 .
$$

The scalar part is the **signless sum**

$$
\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)=\sum_\mu Q_{1\mu}Q_{2\mu}.
$$

The vector part changes the sign of the two mixed terms and of the cross term of the plain product.

## Properties

- **Bilinear.** The product is $\mathbb{C}$-linear in each argument.
- **Left unit.** $e_t^{\natural}\tilde Q_2=\tilde Q_2$, and $e_t$ is a left identity. It is not a right identity: $\tilde Q_1^{\natural}e_t=\tilde Q_1^{\natural}\neq\tilde Q_1$ in general.
- **Not associative.** For instance at $\tilde Q_1=\tilde Q_2=-\vec e_y$ and $\tilde Q_3=\vec e_y$, the left side is $\vec e_y$ and the right side is $-\vec e_y$. The failure is recorded with the counterexamples of *The Relations of the Four Products*.
- **Not the multiplication of an associative algebra.** It is $\mathbb{C}$-bilinear, but it is not associative and it has a unit on the left only.

The full property table, the left multiplications and the annihilators of this product are in *The Relations of the Four Products*.

## Summary

- The quaternionic product is $\tilde Q_1^{\natural}\tilde Q_2$: the plain product with the quaternion conjugation in the first slot.
- It is $\mathbb{C}$-bilinear, with table the plain table with the three vector rows negated.
- Its scalar part is the signless sum $\sum_\mu Q_{1\mu}Q_{2\mu}$.
- It has $e_t$ as a left unit, is not associative, and has no right unit.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1^{\natural}\tilde Q_2$ | the quaternionic product |
| $\varepsilon=(1,-1,-1,-1)$ | the signs of ${}^{\natural}$ in the coordinates |
| $\sum_\mu Q_{1\mu}Q_{2\mu}$ | its scalar part |

## Further Reading

- [The Plain Product](introduction-to-the-algebra-of-biquaternions.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{\natural}$.
- [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the two products with the star.
- [The Relations of the Four Products](the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html), for the comparison and the property table.
