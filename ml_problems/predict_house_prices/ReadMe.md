# Problem 1: Predict house prices (California Housing)

## Question
Given facts about a district in California, predict its median house value.
Regression task: y = MedHouseVal (in units of $100,000), 𝒴 ⊆ ℝ.

## Step 1: Exploration (EDA)

**Data:** California Housing (1990 US census), loaded with
`sklearn.datasets.fetch_california_housing`.

- n = 20,640 districts, p = 8 features, 1 target
- All columns are numeric (float64), no missing values
- Target range: about $15,000 to $500,000

**Findings**
- **The target is capped at $500,000.** The histogram shows a spike at 5.0:
  every district worth more was recorded as 5.0. The model cannot learn
  prices above $500,000. Kept in the data for now, noted as a limitation.
- **Median income is the strongest predictor** (correlation r ≈ +0.69):
  higher income → higher house value, but with a lot of spread.
- **Most other features have weak or no linear correlation** with price
  (|r| < 0.15).
- **Location matters but is not linear:** latitude and longitude have
  correlation close to 0, because expensive areas are specific spots
  (coast near San Francisco and Los Angeles), not a straight-line trend.
  Correlation only measures linear relationships.

**Next step:** build a first model f(x) = θ₀ + θ₁x using median income.
## Step 2: A first model by hand

**Model:** a straight line using one feature, x = MedInc:

f(x | θ) = θ₀ + θ₁·x

- θ₀ (intercept): the prediction when x = 0
- θ₁ (slope): how much the prediction changes when x increases by 1.
  Example: θ₁ = 0.4 means +$10,000 income → +$40,000 predicted price.
- Parameter space Θ = ℝ² (any pair θ₀, θ₁).
  Hypothesis space ℋ = all straight lines. Choosing θ = choosing a model.

**Four hand-picked models:**

| Model | θ₀ | θ₁ | Prediction for MedInc = 5 ($50,000) |
|---|---|---|---|
| A | 0.5 | 0.4 | $250,000 |
| B | 2.0 | 0 | $200,000 (constant model, ignores income) |
| C | 0 | 1.0 | $500,000 |
| D (my guess) | 0.2 | 0.5 | $270,000 |

![four lines over the data](step2_lines.png)

**Findings**
- Different θ give very different predictions for the same district
  ($200,000 to $500,000).
- C is far too steep, B ignores income. A and D both run through the data.
- By eye it is impossible to say whether A or D is better: we need one
  number that measures how far each model is from the real prices.

**Next step:** loss functions and empirical risk, to score each model.