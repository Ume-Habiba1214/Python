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