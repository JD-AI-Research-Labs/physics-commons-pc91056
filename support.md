# How many directions must be used near an axis?

Put
$$
      h_R=R^{-2/3}(\log R)^{1/3}.
$$
For each coordinate axis $i$ call a bond part of the edge layer there if
$$
       |v_i|=1,\qquad l_v=\left(\sum_{j\ne i}v_j^2\right)^{1/2}
                              \ \ge R/a .
$$
Count directions of its projection modulo sign. For any family attaining uniform error at most $C/R^2+O(h_R^2/R^2)$, each of the three edge layers needs at least $c/h_R$ different directions. In fact a fixed positive mass of these bonds lies within $O(R h_R^2)$ of the outer radius in projection. Conversely one can attain that order of error with at most $C'/h_R$ projected directions in each edge layer, using the [upper construction](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/RATE.md) as input. This counts only the specified layers, with no bound of this size asserted for the entire bond set.

## Necessity

For a fixed axis the reflections of [the contact argument](contacts.md) preserve each projected direction modulo sign and its total weight, and the proof applies with the actual uniform error in place of the optimal one. By (5) the layer has total mass $B+O(h_R^2)$, with at most $O(h_R)$ on any one direction. By (4) at least half the total has $s_v-1\le K h_R^2$ for a sufficiently large fixed $K$. This already requires at least $c/h_R$ directions. Indeed the full projected support has maximum angular gap $O(h_R)$ by (5).

## Sufficiency

We specify the upper input to make explicit where slack is needed. The [construction, §§4–6](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/PROOF.md) with its [rate refinement](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/RATE.md) has these properties after symmetrization and axial calibration.

* The uniform error is at most $(C+O(h_R^2))/R^2$, the tension is invariant under signed coordinate permutations and its value on each coordinate axis is $1-C/R^2$.
* Outside the six caps $n=(e+w/R)/\sqrt{1+|w|^2/R^2}$ with $e$ a signed axis, $w\perp e$, $|w|\le L_0$ for a fixed sufficiently large $L_0$, the scaled error has limsup at most $3C/4$.
* For every edge-layer bond at axis $i$ the other two coordinates have absolute value greater than $L_0$. Indeed the corresponding coordinate slab was deleted altogether. Only its own replacements can enter it, and those avoid all other selected slabs by (5) of that construction. Its slab parameter is larger than $L_0$.

Here is why its rate is the one needed. In the refinement the edge angular spacing used is $O(N/R)$ with $N=\lfloor(R\log R)^{1/3}\rfloor$, and the average unscaled radial loss is $O(N^2/R+\log(2N)/N)$. Thus the angular contribution in a cap is $O((N/R)^2)$ after integration across a possible kink, and the radial loss divided by $R$ has the same order. The smooth interior interpolation error $O(R^{-3/2})$ in the scaled cap is smaller. Outside the caps only a uniform $o(1)$ perturbation of the scaled error is required. We use these earlier upper results only for sufficiency and the matching side of the main result.

Use the symmetric family just described. In the plane of projection of one axis split the circle of length $\pi$ into intervals of length at most $h_R$ and number $O(1/h_R)$. Split additionally at the two projected coordinate axes, so that each sine and cosine has constant weak sign on each interval. Use a consistent orientation of the horizontal vectors within each such interval. Their angular weights $m_v$ defined in (3) have sum $O(h_R)$ on the interval by (5). In each interval preserve the sum of weights and the weighted sums of
$$
                  (\cos\beta_v,\sin\beta_v,s_v)
$$
by retaining at most four original sites with adjusted nonnegative weights. This follows by eliminating an affine dependence whenever more than four positive coefficients remain. Use $J_v=m_v/(R l_v)$ for reconstruction with signs shared symmetrically as before. In particular the weighted sum of $s_v-1$ is unchanged. The layers of the three axes are disjoint by the last upper-input property. Do this for each axis and average again over signed coordinate permutations. This last finite averaging costs only a bounded factor in the number of directions.

For any vector $n$ put $c=n_i$ and $z=R\operatorname{proj}_{e_i^\perp}n$. In units of $R^2\tau(n)$ the contribution of the layer is
$$
                        \sum m_v \max(|z\cdot\omega_v|,|c|s_v)
$$
by symmetry. Replacing $s_v$ by one before and after reduction costs $O(|c| h_R^2)$ in total by (4). With threshold one this expression is preserved on every interval where the same linear piece of the maximum applies. At most a bounded number of intervals meet a change of piece, since the functions are two opposite sinusoids and a constant. On each, oscillation is at most $|z|h_R$, with mass $O(h_R)$. Hence the perturbation is $O((|z|+|c|)h_R^2)$, also after the final symmetrization. For unit $n$ this is $O(R h_R^2)=o(1)$. The strict margin away from the caps therefore persists.

On a cap at $e$, use instead the difference of scaled tensions at $e+w/R$ and $e$. For its own layer the change in this difference is $O(h_R^2)$ by the preceding estimate for bounded $z$. All the other compressed layers give **zero difference** both before and after compression. Indeed $|v\cdot e|>L_0\ge |v\cdot w|/R$ and the linear terms cancel by reflection. All axial tensions are preserved exactly. For the layer at its own axis this follows from preservation of the moment of $s_v$. For either other axis it follows from preservation of the sine and cosine moments, since the coordinate dominates the axial threshold there and has fixed sign in each interval. Averaging over the symmetries keeps these same values. Normalization to unit directions now proves the same cap bound as before up to $O(h_R^2)$ in scaled units. The off-cap margin is unaffected. This proves sufficiency.
