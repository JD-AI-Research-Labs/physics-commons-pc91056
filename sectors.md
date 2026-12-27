# Rational sectors force a logarithmic loss

Use the notation of [the contact estimates](contacts.md) and [the angular estimate](angular.md). We give the geometric argument separately. It applies to any nonnegative weights $m_v$ of horizontal directions $\beta_v$ modulo $\pi$ on the layer $1\le s_v\le a<2$. Thus the horizontal vector $x_v$ belongs to $\mathbb Z^2\setminus\{0\}$, its length $\ell_v$ is at most $R$, and $s_v=R/\ell_v$ since $|v_3|=1$. Write $m$ for the resulting angular measure. Suppose $\Delta\ge0$, $\eta=\max\{\sqrt\Delta,R^{-2/3}\}$ and
$$
     m(I)\ \ge\ \frac{B}{\pi}|I|-K_0\eta,\qquad
     \sum_v m_v(s_v-1)\ \le\ K_0\Delta                       \tag{Sec1}
$$
for every angular interval $I$, with fixed $B,K_0>0$. We prove
$$
             \Delta\ \ge\ c R^{-4/3}(\log R)^{2/3}              \tag{Sec2}
$$
for all sufficiently large $R$. In particular no positive lower correction is needed as an input.

Fix $b_0=1/20$, choose $K\ge1$ so large that $K\ge10\pi b_0 K_0/B$, and set $L=KR\eta$. If $L>K(R\log R)^{1/3}$ then (Sec2) already holds. Otherwise
$$
       K R^{1/3}\le L\le K(R\log R)^{1/3},\qquad
       Q=\frac{b_0^2}{64}\min\{L,R/L^2\}.
$$
In particular $\log Q\ge\frac14\log R$ eventually.

For each primitive vector $u$ with positive integer coordinates and $q=|u|\le Q$, take the sector of directions with positive angular offset from $u$ in
$$
                  \frac{b_0}{2qL}\le\theta\le\frac{b_0}{qL}.
$$
These sectors are pairwise disjoint modulo $\pi$. Indeed for distinct primitive vectors the absolute determinant is at least one, so their projective angular separation is at least $1/(qq')$. The sum of the two outer offsets is bounded by $2b_0Q/(Lqq')<1/(qq')$.

On this sector $f(\theta)=Rq\cos\theta$ is decreasing and
$$
       \frac{b_0 R}{4L}\le |f'(\theta)|\le \frac{b_0R}{L}.
$$
The variation $V$ of $f$ is therefore at least $b_0^2 R/(8q L^2)\ge8$. Its range contains at least $V/2$ entire unit intervals $[j,j+1]$ with integer endpoints. In each, take the inverse image of the middle fifth $[j+2/5,j+3/5]$, giving disjoint angular intervals $I$ of length at least $L/(5 b_0 R)$. This choice takes care of angular stability and averaging at once. By (Sec1) and the choice of $K$ each interval carries at least $B|I|/(2\pi)$ in mass. The sector thus has at least $c_1/(qL)$ in these intervals combined.

At any such direction choose the sign of $x_v$ so its angle with $u$ is $\theta$. Since $u\cdot x_v$ is an integer,
$$
     q(R-\ell_v)\ge |Rq\cos\theta-u\cdot x_v|\ge 2/5,
       \qquad
     s_v-1=\frac{R-\ell_v}{\ell_v}\ge\frac{2}{5qR}.
$$
The sector contributes at least $c_2/(q^2 R L)$ to the second sum in (Sec1). No sign choice changes the angular measure.

For each dyadic integer $N\ge2$ with $\sqrt2N\le Q$, count positive integer pairs with $N/2<\max(u_1,u_2)\le N$. Of these $3N^2/4$ pairs, at most
$$
          \sum_{d=2}^{N}\lfloor N/d\rfloor^2
             \le N^2(1/4+1/9+1/3)
$$
are nonprimitive, using an integral for the tail. Hence at least $N^2/18$ are primitive and each has $q^2\le2N^2$. The disjoint sectors in each such group cost at least $c_3/(R L)$. Summing gives
$$
     K_0\Delta\ge\frac{c_4\log R}{R L}
                    =\frac{c_4\log R}{K R^2\eta}.
$$
For large $R$ this rules out $\eta=R^{-2/3}$. Thus $\eta=\sqrt\Delta$ and (Sec2) follows.
