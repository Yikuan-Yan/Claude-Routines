# 02. Pauling 1935 — Ice Residual Entropy R ln(3/2)

- **Citation**: Pauling, L. *The Structure and Entropy of Ice and of Other Crystals with
  Some Randomness of Atomic Arrangement*. **J. Am. Chem. Soc.** 57, 2680–2684 (1935).
  DOI: 10.1021/ja01315a102.
- **Access status**: Confirmed via PaulingBlog summary + Pauling JACS index + UIUC PHYS 596
  course notes (team2_final.pdf).

## 关键结论

For N water molecules in hexagonal ice Ih, the number of microstates consistent with
the Bernal-Fowler ice rules is (Pauling's two independent approximations both give):

$$\Omega = \left(\frac{3}{2}\right)^N$$

so the residual entropy per mole is

$$S_0 = N_A k_B \ln(3/2) = R \ln(3/2) = 8.314 \times 0.4055 = 3.371 \ \text{J/(mol·K)}.$$

## 推导草图 (Pauling's two-step argument)

**Step 1 — naive enumeration.** Each O sees 4 neighboring O via H-bonds. Each O contributes
2 covalent H. The number of ways to choose 2 of 4 directions for the close H positions is
C(4,2) = 6. With no constraints between molecules, naive Ω_naive = 6^N.

**Step 2 — bond-constraint correction.** Each O–O bond has 4 possible local configurations
for its single H (one of 2 ends gets the H, in either of 2 orientations of the donor molecule),
but only 2 of these 4 satisfy "exactly one H per bond". So each O–O bond contributes a
factor 1/2 to the probability that a randomly chosen configuration is consistent.

There are 2N O–O bonds per N molecules (each O has 4 bonds, shared with 1 other O, so
edges = 4N/2 = 2N). The constraint correction is thus (1/2)^{2N} = (1/4)^N.

Combine:
$$\Omega \approx 6^N \cdot (1/4)^N = (6/4)^N = (3/2)^N.$$

## 精度

Pauling's approximation is mean-field (treats bond constraints as independent). Modern
multicanonical simulations (Berg-Muguruma-Okamoto 2007, arXiv:cond-mat/0609211) give
$S_0/R = 0.41068 \pm 0.00012$, vs Pauling's ln(3/2) = 0.40546 — **1.3% high agreement**.

Giauque & Stout 1936 *J. Am. Chem. Soc.* 58:1144 experimental value:
$S_0 = 3.41 \pm 0.20$ J/(mol·K), consistent with Pauling within experimental uncertainty.

## Used for

- Layer 1: dimensional intuition that ice has multi-state degeneracy from geometry alone
- Layer 3 branch B: full combinatorial derivation of $\Omega = (3/2)^N$
- Layer 6: cross-connection to spin ice (same combinatorics, same residual entropy)
