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

## Step 3: Which line is best? Loss and empirical risk

- Residual: r = y − f(x). Errors are made non-negative with a loss:
  L2 = (y − f(x))², L1 = |y − f(x)|. L2 punishes big errors more.
- Empirical risk = mean loss over all districts (MSE for L2, MAE for L1).
- Best model: θ̂ = argmin R_emp(θ)  (argmin returns the θ, min returns the risk).

| Model | θ₀ | θ₁ | MSE | MAE |
|---|---|---|---|---|
| A | 0.5 | 0.4 | 0.703 | 0.625 |
| B (constant) | 2.0 | 0 | 1.336 | 0.900 |
| C | 0 | 1.0 | 5.172 | 1.896 |
| D (my guess) | 0.2 | 0.5 | 0.730 | 0.643 |

**Findings**
- A wins on both MSE and MAE. My visual guess D was worse: always measure.
- Using income roughly halves the error of the constant model (0.70 vs 1.34).
- MAE 0.625 means predictions are off by about $62,500 on average.
- Grid search (21 × 21 = 441 lines, step 0.05) found θ₀ = 0.5, θ₁ = 0.4,
  MSE 0.703. The true best lies between grid points.
- Grid search does not scale: 9 parameters with 21 values each would need
  21⁹ ≈ 794 billion tries.

## Step 4: Let the computer find θ (gradient descent)

**Idea:** start with θ = (0, 0) and repeatedly take a small step downhill
on the MSE: θ ← θ − α · gradient.

- g0 = −2 · mean(residual): should the line move up or down?
- g1 = −2 · mean(residual · x): should the line tilt steeper or flatter?
- α (learning rate) = step size. 2,000 iterations.

**Result (α = 0.01):** θ₀ = 0.450, θ₁ = 0.418, MSE = 0.70113.
Better than grid search (0.7027), and found without trying every line.

![learning curve](step4_learning_curve.png)

**Learning rate experiment** (2,000 iterations each):

| α | Final MSE | What happened |
|---|---|---|
| 0.001 | 0.70727 | too small: correct but slow, not finished |
| 0.01 | 0.70113 | good: done after ~1,000 iterations |
| 0.05 | 0.70113 | fastest: done after ~100 iterations |
| 0.08 | exploded | too big: MSE grew to ~10³⁰³, then nan |

**Findings**
- The MSE drops steeply in the first few iterations, then improves slowly.
- The best learning rate lies just below the point where training explodes.
- If the loss goes up or becomes nan, lower the learning rate first.

**Next step:** the exact solution (normal equation) and all 8 features.