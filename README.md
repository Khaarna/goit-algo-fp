# Task 7: Monte Carlo Dice Simulation

Simulation of 1 000 000 rolls of two dice. For each roll the sum of both dice is recorded and the probability of each sum (2–12) is calculated.

## Results

| Sum | Monte Carlo | Analytical | Difference |
|-----|-------------|------------|------------|
| 2   | 2.81%       | 2.78%      | 0.0003     |
| 3   | 5.53%       | 5.56%      | 0.0002     |
| 4   | 8.32%       | 8.33%      | 0.0002     |
| 5   | 11.10%      | 11.11%     | 0.0001     |
| 6   | 13.88%      | 13.89%     | 0.0001     |
| 7   | 16.63%      | 16.67%     | 0.0004     |
| 8   | 13.93%      | 13.89%     | 0.0004     |
| 9   | 11.15%      | 11.11%     | 0.0004     |
| 10  | 8.29%       | 8.33%      | 0.0004     |
| 11  | 5.59%       | 5.56%      | 0.0003     |
| 12  | 2.77%       | 2.78%      | 0.0001     |

## Conclusions

The Monte Carlo results closely match the analytical probabilities. The maximum difference for any single sum is 0.0004 (0.04%), which is very small.

The analytical probabilities come from counting how many ways each sum can be rolled out of 36 total combinations (e.g. sum 7 has 6 ways: 1+6, 2+5, 3+4, 4+3, 5+2, 6+1 -> 6/36 = 16.67%). With 1 000 000 rolls the Monte Carlo estimates converge very close to these exact values.

This confirms that the Monte Carlo method is reliable for probability estimation - the more rolls, the closer the results get to the true probabilities (law of large numbers).
