# Why the bonds must cover every sufficiently long arc

Use [the four-contact estimates](contacts.md). We show that for every arc $I$ in the circle of length $\pi$,
$$
           \left|m(I)-B|I|/\pi\right|=O(\sqrt\Delta).             \tag{5}
$$
This includes any endpoint convention. The main obstacle is that the circular test gives only integrated errors. We first use the two different translations coming from the two positive thresholds of the dual test to get uniform errors. Variation in radius then separates the two ends of each moving window.

## 1. Commuting the two contact kernels

Put $\sigma=m-B\lambda$, and for $r>1$ let
$$
 \begin{split}
   f_r(\theta)&=(|\cos\theta|-1/r)_+,\qquad H_r=f_r*\sigma,\\
   P&=H_a,\qquad Q=H_b,\qquad
   G(\theta)=\sum_{s_v=0}m_v|\cos(\theta-\beta_v)|-A.
 \end{split}
$$
Convolution here integrates the translated function against the indicated measure. By (3) and (4), at $A$ the contact error apart from $F(0)+C$ is $AG$. At $a$ it is $a(G+P)+O(\Delta)$. At $b$ it is $b(G+Q)+O(\Delta)$ plus a **nonnegative** contribution of thresholds above $a$. Therefore
$$
             G\le O(\Delta),\qquad G+P\ge -O(\Delta),
                  \qquad G+Q\le O(\Delta)                       \tag{6}
$$
pointwise, with $\|G\|_1+\|P\|_1+\|Q\|_1=O(\Delta)$. Indeed the first two norm estimates follow from (4). For the third, $\int Q\,d\lambda=O(\Delta)$ by the total mass estimate for $m$, and the positive part is controlled by (6). In particular $P\ge-O(\Delta)$ and $Q\le P+O(\Delta)$ everywhere.

Let $T_r h(\theta)=h(\theta-u_r)+h(\theta+u_r)$. On this circle in distributions with respect to ordinary angular length,
$$
             (D^2+1)f_r=\sin u_r(\delta_{-u_r}+\delta_{u_r})
                             -r^{-1}{\bf1}_{[-u_r,u_r]}\,d\theta.
$$
This follows by the two derivative jumps and the cosine equation on the interior. By commutativity,
$$
                   [(D^2+1)f_b]*P=[(D^2+1)f_a]*Q .
$$
Both indicator terms are $O(\Delta)$ in supremum norm by the integral estimates. Thus
$$
                  \sin u_b\, T_b P=\sin u_a\, T_a Q+O(\Delta).
                                                                  \tag{7}
$$
At a point shifted from a maximizer of $P$ by $u_b$, the left sum of translates contains $\max P$ and a term bounded below by $-O(\Delta)$. The right sum is at most $2\max P+O(\Delta)$ before multiplication by $\sin u_a$. By the strict gap (2), $\max P=O(\Delta)$. It follows from (6) that $G$ is uniformly $O(\Delta)$ and $Q$ is bounded above by $O(\Delta)$. Equation (7) now bounds $Q$ below as well. In particular
$$
                  \|P\|_\infty+\|Q\|_\infty+\|G\|_\infty=O(\Delta).
                                                                  \tag{8}
$$

## 2. Recovering a moving window by changing the radius

Write $u=u_a$, $h=\sqrt\Delta$. We can assume $h$ arbitrarily small, since the total mass is bounded. Applying the derivative identity to $P$ gives
$$
     P''+P=\sin u\, T_a\sigma
                   -a^{-1}\sigma([\theta-u,\theta+u])\,d\theta , \tag{9}
$$
where $T_a$ on measures denotes the sum of the two translations. The window is a bounded function, and the negative part of $T_a\sigma$ is dominated by $2B\lambda$. In particular $P''\ge-K\,d\theta$. The one-sided derivatives exist since $P''$ is a finite measure. They have magnitude $O(h)$ by (8): compare with the forward and backward secant slopes over length $h$ after adding a quadratic of second derivative $K$. Equivalently, both secant errors in the needed direction are at most $Kh/2$. Integrating (9) on any interval, using either one-sided derivative at each endpoint, yields
$$
                           m(I)\le K'(|I|+h).                    \tag{10}
$$
Indeed this bounds the sum of the two translated masses and both are nonnegative. Translate the test interval appropriately and keep either mass. In particular single atoms cost $O(h)$.

For $|r-a|\le h$, (3) and (4) give
$$
       F(r,\theta)=F(0)+W_0(r)+r(G(\theta)+H_r(\theta))+O(\Delta).
$$
All thresholds between $a$ and $a+h$ together have mass $O(\Delta)$ by (4). Replacing those in $[1,a]$ by one also costs $O(\Delta)$. Since $W_0(a)=W'_0(a)=0$ and $W_0$ is smooth here, the lower bound on $F$ and (8) imply $H_{a\pm h}\ge-O(\Delta)$ uniformly.

For either sign the expansion at fixed $\theta$ is
$$
 H_{a\pm h}(\theta)=P(\theta)
       \ \pm\ \frac{h}{a^2}\sigma([\theta-u,\theta+u])+O(h^2).
$$
Away from the two moving endpoints this is the expansion of $-1/r$ on the contributing set, or zero. The endpoints move by $O(h)$, and each swept interval has total variation mass $O(h)$ for $\sigma$ by (10), while the kernel and the proposed increment there cost $O(h)$. Thus both expansions hold including endpoints. Comparing the two lower bounds with (8) proves
$$
                     |\sigma([\theta-u,\theta+u])|=O(h)          \tag{11}
$$
uniformly.

## 3. Separating the two endpoints

Integrating (9) again, now using (11), gives
$$
                  \sigma(I+u)+\sigma(I-u)=O(h)
$$
for every arc, by the derivative bound and (8). On the other hand, subtract (11)'s window values at the two ends of $I$. Cancellation, or writing the window as a difference of two cumulative functions on the periodic lift, gives
$$
                  \sigma(I+u)-\sigma(I-u)=O(h).
$$
One may use half-open arcs throughout, since (10) controls all endpoint atoms. Adding proves (5). In particular no positive fraction of an angular interval much longer than $h$ can be left without its prescribed mass if that fraction is itself an interval.
