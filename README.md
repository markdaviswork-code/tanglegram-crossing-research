# How tangled can evolutionary trees be?

**Mathematical Phylogenetics and Tanglegram Crossing Number Research**  
[Read the illustrated paper (PDF)](Tanglegrams_Rev2.pdf) · [Reproduce the results](#reproduction-and-review) · [View the examples](examples.json)

A **tanglegram** links corresponding leaves of two rooted binary trees. Imagine hosts on the left and their symbionts on the right. You can swap the branches at any fork without changing the relationships. How many pairs of lines must still cross after the best possible rearrangement?

![Two complete trees on 16 leaves in an optimal layout](layout.svg)

**48 crossings remain.** Each line joins two leaf positions. Color tracks the two main branches on the left. The labels are local to each tree. This drawing attains the minimum for this particular matching.

## What the examples establish

| Leaves | Earlier construction [2] | Our minimum | Increase |
|---:|---:|---:|---:|
| 16 | 44 | 48 | +4 |
| 32 | 208 | 220 | +12 |
| 64 | 912 | 944 | +32 |
| 128 | 3,840 | 3,926 | +86 |

Each minimum gives a lower bound on the worst case over all tree pairs. The exact worst cases remain open here. The examples are synthetic. Crossings alone cannot identify evolutionary events.

> **Review status** · AI-generated research draft. The separate argument for all sizes proposes a linear gap from the random-layout average. It awaits independent mathematical review.

---

# From crossings to a signed score

## The quantity of interest

There are $C(n)=n(n-1)/2$ unordered pairs of matching edges. Each pair crosses with probability one half under independent random swaps. Let $\gamma(n)$ be the largest minimum crossing count over all tanglegrams of size $n$. Define the gap

$$D(n)=\frac{C(n)}{2}-\gamma(n).$$

The question is how much improvement even the hardest instance permits over a random layout. We propose that this improvement grows linearly with $n$.

## One sign per fork

Give each fork a sign of $+1$ for its original order or $-1$ for a swap. A pair of leaves reverses order exactly when its lowest common ancestor swaps. For each matching-edge pair, add $+1$ for agreeing orders or $-1$ for opposite orders to the matrix cell indexed by those two ancestors [2].

At a left and a right fork, let $N_{ij}$ count matches from child $i$ to child $j$. Only pairs using different children on both sides contribute. Their signed count is

$$M_{uv}=N_{00}N_{11}-N_{01}N_{10}.$$

With sign vectors $x,y$, the score $x^T M y$ counts agreements minus crossings. For a fixed $x$, choose each right sign independently to make its contribution nonnegative. Thus

$$B(M)=\max_{x,y} x^T M y=\max_x\sum_v |(x^T M)_v|.$$

> **Conversion rule** · The minimum crossing count of this instance is $(C(n)-B(M))/2$. Negating every left sign negates the score, so $B(M)$ also bounds its absolute value.

## A lower bound for every size

Merge the left tree from the leaves up. The number of odd-sized active subtrees drops from $n$ to $n\bmod 2$. Only an odd–odd merge decreases it, by two. Thus $\lfloor n/2\rfloor$ rows have an odd number of terms. For any right signs each such row has absolute score at least one. Optimizing the left signs gives $D(n)\geq \lfloor n/2\rfloor/2$.

---

# A matching built one bit at a time

## Complete trees with 2ᵏ leaves

Label each leaf by a $k$-bit word. A depth-$a$ node consists of all words with a given prefix of length $a$. For every $a+b=k-1$ choose a sign matrix $S_{a,b}$ with $2^a$ rows and $2^b$ columns.

To compute the output word for an input, start at $b=0$. Let $u$ be the first $a=k-1-b$ input bits, and $v$ the first $b$ output bits already written. Read input bit $b$, counting from the least significant end. Append that bit to the output, complementing it if $S_{a,b}[u,v]$ is negative. Repeat up to $b=k-1$.

**Why this is a permutation.** Given an input prefix of length $k-b$ and an output prefix of length $b$, recover the missing input bits in reverse step order. Each step has the input prefix and the earlier output bits needed to undo the complement. Taking $b=k$ proves bijectivity.

## Which forks interact?

A prefix rectangle specifies the first $a$ bits on the left and the first $b$ bits on the right. For $a+b\leq k$ it contains exactly $2^{k-a-b}$ matches, by extending prefixes to total length $k$.

![Depth pairs for 16 leaves](layers.svg)

*The four colored cells mark the only interacting depth pairs when k = 4. Each row and column represents a depth, not an individual fork.*

- **Below the threshold** $(a+b\leq k-2)$, the four child counts are equal. The determinant vanishes.
- **At the threshold** $(a+b=k-1)$, the two points split both ways. Their order gives exactly the prescribed sign.
- **Above the threshold** $(a+b\geq k)$, at most one point remains.

Each depth meets only one opposite depth. Different blocks therefore use disjoint sign variables, and their maxima add exactly.

---

# Choosing signs and checking the result

## Walsh blocks

Set $r=2^{\min(a,b)}$ and $s=2^{\max(a,b)}$. Start with a square Walsh matrix of order $r$. Its entry for two binary labels is $(-1)$ raised to their bitwise dot product modulo two. Repeat its columns to width $s$, transposing if the taller dimension is required.

Two distinct rows are orthogonal. Pair columns whose labels differ at one bit where the row labels differ. Their contributions to the inner product cancel. Thus for any $r$ row signs the $s$ column scores have sum of squares $rs$. By Cauchy–Schwarz the sum of their absolute values is at most $s\sqrt r$. Since $rs=n/2$, summing over blocks gives

$$B(M)\leq \frac n2\sum_{a=0}^{k-1}2^{-\min(a,k-1-a)/2}\leq \frac{n}{1-1/\sqrt 2}.$$

Every exponent index occurs at most twice. The one-leaf case has score zero. This proves a linear upper bound on the gap along powers of two.

## Two exact calculations

For each small block, enumerate signs on its shorter side and sum absolute scores on the other. One sign can be fixed because flipping all signs on both sides preserves the score.

| Leaves | Block maxima | Total score | Minimum crossings |
|---:|:---|---:|---:|
| 16 | 8, 4, 4, 8 | 24 | (120 − 24) / 2 = **48** |
| 32 | 16, 8, 8, 8, 16 | 56 | (496 − 56) / 2 = **220** |

**Direct check.** For 16 leaves, a second program tries all 32,768 left layouts. At each right fork it chooses whichever child order contributes fewer inversions. Every edge pair belongs to exactly one right fork.

**Independent reconstruction.** A third program reads the tree descriptions and counts inversions before and after individual and paired swaps. The double difference of signed scores isolates four times one matrix entry. The program then finds the independent blocks from the nonzero entries, without assuming Walsh structure.

---

# Building a tree for any leaf count

The remaining argument is a proposed existence proof. The goal is to find one instance with $B(M)=O(n)$ for every $n$. We can upper-bound separate contributions before adding them, even if they share switches.

## Partition the matching into groups

Write $n$ as a sum of distinct powers of two. For example, $23=16+4+2+1$. For each set bit $j$, form a group of $2^j$ matched pairs and define

$$q=\lfloor 2j/5\rfloor,\qquad t=j-2q,\qquad h=j-q=q+t.$$

Use every pair $(u,v)$ of $q$-bit prefixes as a box. In each box independently choose two independent uniform $t$-bit masks $X,Y$. For each $t$-bit word $w$, give one match these left and right addresses, where juxtaposition means concatenation and $\oplus$ means exclusive OR.

$$A=u\,(w\oplus X),\qquad B=v\,(\mathrm{reverse}(w)\oplus Y).$$

Each box uses every suffix once on each side. Empty words are allowed. For prefix lengths $q\leq a,b\leq h$, restrictions fix bits at opposite ends of $w$. The rectangle count is $2^{j-a-b}$ if $a+b\leq j$, and at most one otherwise. For shorter prefixes, sum over compatible boxes. If $a<q$, then $a+b<j$ because $b\leq h$. The same holds with sides exchanged.

## Resolve ties between addresses

Build a binary prefix tree on each side. At a prefix where several groups finish, split off each finishing group in increasing $j$ before branching on another bit. Suppress unary nodes. Address length $h$ is nondecreasing with $j$, so a smaller group exits first even in a tie.

Each fixed left address in group $j$ has one point for each right prefix $v$. Attach a private complete tree, using the power-of-two matching to map $v$ to a leaf. Repeat on the right using $u$. Within a left address, right comparisons depend only on the first $q$ right bits. Thus each private tree costs $O(2^q)$ in score, or $O(2^h 2^q)=O(2^j)$ per side. Distinct points in one group cannot share both addresses. Different groups never use a private fork for their comparison.

---

# Why the box scores average to zero

## Separate the comparisons

Fix groups $j\leq k$, using $q,t,h$ for group $j$. Exclude the private comparisons. Let $a$ and $b$ be the lengths of the common left and right prefixes before the first differing bit. For $j<k$, agreement through all $h$ bits means an exit, indexed by depth $h$.

If $a<q$, each fixed right address in either group has equal counts in both left children of the given prefix. Each opposite box prefix occurs once, and the larger group has at least $q$ prefix bits. The signed contribution cancels for each right comparison, even at an exit. Exchanging sides handles $b<q$. Only $q\leq a,b\leq h$ remain.

## Independence and size

Fix depths and switch signs, indexing even unused switches by their possible prefixes. Both points must share their first $q$ bits on both sides. Split the score into $m=2^{2q}$ variables, one per coarse box. For $j<k$, each variable uses that smaller box and all larger-group boxes extending its two prefixes. These sets of masks are disjoint across coarse boxes, so the variables are independent.

Each of the $2^t$ smaller points has at most $\max(1,2^{k-a-b})$ possible partners by the prefix count. Thus the absolute score per box is bounded by

$$L=2^t\max(1,2^{k-a-b}).$$

## Centering for two different groups

Average over **both groups**. Within a coarse box, the expected count at each address pair is constant in each group. Indeed, each fine box has uniform expected counts across its suffix pairs by the independent masks, and every fine box has the same size. Independence between groups makes the expected count of cross-group pairs the product of these two constant intensities.

At any ordinary comparison, exchanging the two child bits for both addresses preserves the common prefix and reverses the order. Uniform expected pair counts give equal weight to the two orders. This cancels the mean with fixed signs unless both comparisons are exits.

**Within one group**, toggle the relevant mask bit on one side of the box. Both endpoints flip together, preserving the first difference and reversing its order. The mask distribution is unchanged. No exit occurs in this case.

---

# From a fixed layout to all layouts

## The cost of optimizing the switches

For fixed signs let $Z$ sum the independent centered scores from the previous section. The chord bound on the exponential over $[-L,L]$ and $\cosh z\leq e^{z^2/2}$ give, for $\lambda>0$,

$$\mathbb E e^{\lambda Z}\leq e^{m\lambda^2 L^2/2}.$$

There are at most $H=2^{2^a+2^b}$ assignments at these depths. Apply Jensen’s inequality, bounding the exponential of the maximum absolute score by the sum over assignments and both signs. The expected maximum is at most $\log(2H)/\lambda + m\lambda L^2/2$. Minimizing over $\lambda$ gives

$$L\sqrt{2m\log(2H)}\leq 3L\,2^{q+h/2}.$$

Here $a,b\leq h$ and the logarithm is natural. Substituting the box bound and $t+2q=j$ gives $3\cdot 2^j\max(1,2^{k-a-b})\,2^{h/2-q}$.

## Three cases in the sum

**Ordinary shallow pairs.** If $a+b\leq j-2$, neither comparison is an exit since $h+q=j$. All four child counts in each group are equal. The determinant and its cross-group terms vanish.

**Other centered pairs.** For $a+b\geq j-1$, the partner factor times $2^j$ is at most $2^{k+1}$. Each depth pair therefore costs at most $6\cdot 2^k 2^{h/2-q}$ in expectation. Since $h/2-q\leq -j/10+3/2$, the sum over $j\leq k$ is $O(2^k)$ even after multiplying by $(j+1)^2$ possible depth pairs.

**Two exits.** For $j<k$ and $a=b=h$, count pairs directly. Since $2h-j\geq j/5$, the cost is at most $2^j+2^k 2^{-j/5}$. Summing over $j<k$ costs $O(2^k)$.

## Proposed conclusion

Summing over the set bits $k$ costs $O(n)$, including private comparisons. Some choice of masks therefore has maximum score $O(n)$. Combining with the universal lower bound yields

$$D(n)=\tfrac12\binom n2-\gamma(n)=\Theta(n).$$

---

# Reproduction and review

Use Python 3.12 with assertions enabled. The programs use only the standard library. Run these commands from the extracted folder.

~~~sh
python run.py
python check.py
python run.py | python verify32.py
python audit.py
python centering.py
python arbitrary.py 23 0
~~~

## What each check establishes

- **run.py** prints two Newick trees and a permutation. Entry $i$ gives the right leaf matched to left leaf $i$, numbered from zero. The final JSON line and claim.json give the exact interval $[220,220]$ for this specific pair.
- **check.py** enumerates left layouts through 16 leaves. **verify32.py** independently reconstructs the score matrix from inversions.
- **audit.py** checks the exit, cancellation and support rules on 213 sampled tree pairs with 1 to 511 leaves.
- **centering.py** checks exact signed sums over 192,780 local mask and box cases for 45 group pairs with $1\leq j\leq k\leq 9$. It fixes one coarse prefix by symmetry and sums over its fine boxes by linearity.
- **arbitrary.py** prints sampled trees with matching labels. The proof does not say every sample attains the bound.

## Revision and review priorities

The earlier draft tried to reverse the order by flipping only a smaller-group bit while holding the other group fixed. That change can remove a comparison entirely. The revised argument uses the joint expected counts of both groups. Please examine the exit rule, the joint averaging step and the final summation. Finite tests alone cannot establish the all-size claim.

## References

[1] Left to Solve. [Largest crossing number of a size-n tanglegram](https://lefttosolve.com/biology/p/tanglegram-maximum-crossing-number). Biology challenge, accessed December 20, 2026.

[2] É. Czabarka, J. Liu and L. A. Székely. [The Largest Crossing Number of Tanglegrams](https://arxiv.org/abs/2307.04309). *Electronic Journal of Combinatorics* 31 (2024), P1.57. See Theorem 1 and Section 3.
