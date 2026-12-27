# The constraints at the four radii

Use the notation of [the statement](README.md). We recall the ingredients from [Zhang and Cui §2](https://github.com/DelicateNorman/cubic-ising-anisotropy/blob/a267eae19178ea8b7853f9a811391de0e76fecd6/proof.tex) and [Kuang §1](https://github.com/fykuang02/open-problem/blob/34fc8ed90f12afde5feca90421367adfb9ac7a6c/problems/PC-91056/README.md), keeping pointwise inequalities as well as mean estimates.

Work on the circle $\mathbb T=\mathbb R/\pi\mathbb Z$ with uniform probability $\lambda$. An interval has ordinary angular length $|I|$ and mass $|I|/\pi$. The mean of $(r|\cos\theta|-s)_+$ is
$$
 K(r,s)=\begin{cases}
  \dfrac2\pi\big(\sqrt{r^2-s^2}-s\arccos(s/r)\big),&r>s,\\
  0,&r\le s .
 \end{cases}
$$
For the constants $A,B,a,b$ write
$$
 W_0(r)=Ar+B K(r,1)-r^2/2,\qquad C=A^2/4.
$$
The defining equations are
$$
           W_0(a)=0,\quad W'_0(a)=0,\qquad
           W_0(b)=2C,\quad W'_0(b)=0.                            \tag{1}
$$
We use the solution with $1.064<a<1.066$, $1.8<b<1.95$. Here $0.49<A<0.53$ and $1.60<2B/\pi<1.64$. Set
$$
 u_r=\arccos(1/r)\quad(r>1),\qquad
 k=K(a,1)/K(b,1),\qquad t=(a-kb)/A.
$$
In particular $0<k<0.05$, $t>1$, and the crucial strict inequality is
$$
                         2\sin u_a<\sin u_b .                   \tag{2}
$$
Indeed $2\sin u_a<0.70$ and $\sin u_b>0.83$ by squaring at the indicated endpoints.

For clarity, existence and uniqueness in these ranges can be checked in one variable. For $x$ in the closed interval for $a$ put $u=\arccos(1/x)$,
$$
       \beta(x)=x^2/(2u),\qquad
       A(x)=x-\beta(x)\sqrt{1-x^{-2}}.
$$
These are forced by the first two equations with $a=x$ and $B=\pi\beta/2$. For each $x$ the last equation has exactly one solution $b=b(x)$ in the indicated interval by the signs of $W'_0$ at the endpoints and $W''_0<-1/2$ throughout that interval. Let $D(x)=W_0(b(x))-A(x)^2/2$. The endpoint signs of $D$ are positive and negative respectively. One may use the endpoint bounds in [the upper construction, §1](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/PROOF.md) or the independent rational check below. Differentiating $W_0(x)=0$ along the curve gives $x A'+ B' K(x,1)=0$, so
$$
    D'(x)=B'(x)\big[K(b,1)-(b-A)K(x,1)/x\big]<0.
$$
Indeed $\beta'<0$ since $2u<1/\sqrt{x^2-1}$, and the bracket is positive by the bound on $k$. The remaining inequalities are checked by [exact rational bounds](verify.py). This specifies the same constant as in (1) without relying on rounded contact values.

## The angular measures

Take a minimizer. It exists since the objective is continuous, the zero choice gives error one and bounded tension on the three axes bounds every coefficient. Average its couplings under reflection in the third coordinate and under horizontal inversion. The uniform error cannot increase and all constraints persist. Only the resulting symmetric minimizer is needed.

Write $e=e_3$, $\omega=(\cos\theta,\sin\theta,0)$ and extend the tension by homogeneity. For a bond $v$ with horizontal length $l_v>0$, set
$$
     m_v=R J_v l_v,\qquad
     s_v=R|v_3|/l_v,\qquad
     \beta_v=\arg(v_1+i v_2)\pmod\pi .
$$
Each sign is still included in the sum. Every threshold $s_v$ is zero or at least one. With $F(0)$ the value at zero,
$$
\begin{split}
 F(r,\theta)&=R^2[\tau_J(e+r\omega/R)-1]-r^2/2,\\
 F(r,\theta)-F(0)+r^2/2
   &=\sum_{l_v>0} m_v(r|\cos(\theta-\beta_v)|-s_v)_+.           \tag{3}
\end{split}
$$
This uses the reflection average of two absolute values. Bonds parallel to $e$ contribute only constants.

It suffices to treat $R^2 E_R\le C+1$. Choose a fixed $K_1$ large and put
$$
       \Delta= R^2 E_R-C+K_1/R^2 .
$$
Uniformly on $0\le r\le2$, homogeneity and the Taylor bound for $\sqrt{1+r^2/R^2}$ give $|F(r,\theta)|\le C+\Delta-R^{-2}$. All big-O constants below are uniform for these designs. Write $\overline F$ for the angular mean. The functional
$$
 \mathcal L f=\frac{t f(A)+k f(b)-f(a)-(t+k-1)f(0)}{t+k}
$$
annihilates affine functions. For $s\ge1$ it is nonnegative on $K(\cdot,s)$, with equality at one. Indeed on $[1,a)$ the ratio $K(a,s)/K(b,s)$ has strictly negative derivative. For $u=\arccos(s/r)$ we have $s\partial_s\log K(r,s)=-u/(\tan u-u)$, increasing in $u$ since $\tan u/u$ increases. For $a\le s<b$ only the positive term at $b$ remains, and for $s\ge b$ both vanish. Consequently for some fixed $\delta>0$ with $a+\delta<b$,
$$
       \mathcal L K(\cdot,s)\ge c(s-1)
                              \quad(1\le s\le a+\delta).
$$
This follows by continuity including the strictly positive right derivative at one.

As $W_0(A)=W_0(b)=2C$ and $W_0(0)=W_0(a)=0$, (3) yields
$$
 2C+ \sum_{s_v\ge1} m_v \mathcal L K(\cdot,s_v)
            =\mathcal L\overline F\le 2(C+\Delta-R^{-2}).
$$
Thus $\Delta\ge R^{-2}$. All four individual contact deficits from the signed bounds $\pm(C+\Delta)$ have integrals $O(\Delta)$, because they are nonnegative and each enters the difference $2(C+\Delta)-\mathcal L\overline F$ with a fixed positive weight. We obtain
$$
 \begin{split}
      &F(0)=-C+O(\Delta),\qquad
       \|F(r,\cdot)+C-W_0(r)\|_{L^1(\lambda)}=O(\Delta)
                      \quad (r=A,a,b),\\
      &\sum_{1\le s_v\le a+\delta}m_v(s_v-1)=O(\Delta).
 \end{split}                                                     \tag{4}
$$
Here and throughout, sums over thresholds refer only to $l_v>0$.

Let
$$
                 m=\sum_{1\le s_v\le a}m_v\delta_{\beta_v}.
$$
The zero layer has mean coefficient $(2/\pi)\sum_{s_v=0}m_v=A+O(\Delta)$ by (3) at $A$. At $a$ replacing every threshold in $[1,a]$ by one costs $O(\Delta)$ pointwise by (4). Since $K(a,1)>0$, taking the mean gives $m(\mathbb T)=B+O(\Delta)$. All this uses only the circular test and its near-equality conditions. The next step uses the coupling of **different angles** at the two contacts above one.
