# Reading the 95 % intervals

The numbers in square brackets in the results, for example
`20.0 % [16.0, 24.1]`, are 95 % confidence intervals. This note explains
how to read them. Examples are from Table 8.6 (`tab:exp:rq1`), Token
Passing at 16 agents.

## What the bracket says

The first number is the average over the 20 test seeds. The bracket is the
range in which the true average plausibly lies, given how much the seeds
differ from each other.

- **Demand over fixed storage: 20.0 % [16.0, 24.1].** On average orders are
  20 % faster. The whole bracket is above zero, so the gain is real.
- **Congestion-aware over demand storage: -0.1 % [-2.7, 2.4].** The average
  is about zero and the range runs from clearly negative to clearly
  positive. Zero is inside it, so the data cannot tell the two rules apart.

## Three rules for reading one

1. **Zero inside the bracket.** No difference is shown. This does not prove
   there is none, only that 20 seeds cannot show one.
2. **The whole bracket on one side of zero.** The difference is real, and in
   that direction.
3. **A narrow bracket means a precise result**, with seeds that agree. A
   wide bracket means the seeds vary a lot, and 20 seeds are too few to pin
   the value down.

## How it is made

1. Take the difference between the two rules on each of the 20 seeds. Both
   rules face the same orders on a seed, which is why the comparison is
   paired.
2. Take the mean of the 20 differences.
3. Add and subtract about twice its standard error (the t-interval with 19
   degrees of freedom, 2.093 times the standard error).

"95 %" means that if the whole test were repeated many times, about 95 of
every 100 such brackets would hold the true average.

## The "faster" column

It counts the seeds out of 20 on which one rule beat the other. It is a
second, simpler check. 13 of 20 is not far from a coin flip, which fits the
bracket holding zero. 20 of 20 fits a bracket far from zero.

## Intervals for a share

For the learned controllers the same reading applies to the served share,
for example `+0.136 [0.119, 0.152]` for the centralised controller. Zero is
not inside, so it serves more under congestion-aware storage, on the same
seeds. Each rule has its own trained policy, so this mixes the rule with the
training run.
