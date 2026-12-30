# Midterm 2 note sheet

Code

[Download the PDF](midterm2-note-sheet.pdf)

|  |  |
|----|----|
| [Confusion matrix](https://morrison-lab.github.io/lds/chapters/metrics.html#def-confusion-matrix) rows: the true class | $Y$ |
| Confusion matrix columns: the predicted class | $\hat Y$ |
| True positives | $T_p$ |
| False positives | $F_p$ |
| False negatives | $F_n$ |
| True negatives | $T_n$ |
| Total | $N = T_p + F_p + F_n + T_n$ |
| [Accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) | $\widehat{\mathrm{Acc}} = (T_p + T_n)/N$ |
| [Precision](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision) | $\hat{P} = \frac{T_p}{T_p + F_p}$ |
| [Recall](https://morrison-lab.github.io/lds/chapters/metrics.html#def-recall) | $\hat{R} = \frac{T_p}{T_p + F_n}$ |
| [Specificity](https://morrison-lab.github.io/lds/chapters/metrics.html#def-specificity) | $\widehat{\mathrm{TNR}} = \frac{T_n}{F_p + T_n}$ |
| [False positive rate](https://morrison-lab.github.io/lds/chapters/metrics.html#def-false-positive-rate) | $\widehat{\mathrm{FPR}} = \frac{F_p}{F_p + T_n}$ |
| $F_1$ score | $\widehat{F_1} = \frac{2 \hat{P} \hat{R}}{\hat{P} + \hat{R}}$ |

Table 1: Performance metrics.

|  |  |
|----|----|
| [Logistic function](https://morrison-lab.github.io/mcs/functions.html#def-logistic-function) | ${\operatorname{expit}\mathopen{}\left(z\right)\mathclose{}} = \frac{1}{1 + \text{e}^{-z}}$ |
| Value at zero | ${\operatorname{expit}\mathopen{}\left(0\right)\mathclose{}} = \frac{1}{2}$ |
| [Symmetry](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#prp-sigmoid-symmetry) | ${\operatorname{expit}\mathopen{}\left(-z\right)\mathclose{}} = 1 - {\operatorname{expit}\mathopen{}\left(z\right)\mathclose{}}$ |
| [Derivative](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#prp-sigmoid-derivative) | $\operatorname{expit}'\mathopen{}\left(z\right)\mathclose{} = {\operatorname{expit}\mathopen{}\left(z\right)\mathclose{}}\mathopen{}\left(1 - {\operatorname{expit}\mathopen{}\left(z\right)\mathclose{}}\right)\mathclose{}$ |
| [Logistic regression model](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) | ${\Pr\mathopen{}\left(Y= 1 \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\operatorname{expit}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ |
| [Odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) | $\omega= \pi/ (1 - \pi)$ |
| [Log odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) (logit) | $\eta= \ln \dfrac{\pi}{1 - \pi}$ |
| Probability to [log odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) | $\pi\underset{\xleftarrow[\omega/ (1 + \omega)]{}}{\xrightarrow{\pi/ (1 - \pi)}} \omega\underset{\xleftarrow[\text{e}^{\eta}]{}}{\xrightarrow{\ln \omega}} \eta$ |
| Logistic regression model, log-odds form | $\eta= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ |
| [Odds multiplier](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#thm-odds-multiplier) of $\beta_{j}$ | $\text{e}^{\beta_{j}}$ |
| [Threshold](https://morrison-lab.github.io/lds/chapters/metrics.html#def-threshold) rule | ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathbb{1}\mathopen{}\left({\Pr\mathopen{}\left(Y= 1 \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} > \theta\right)\mathclose{}}$ |
| [Decision boundary](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#thm-decision-boundary-hyperplane) at a threshold | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} = \ln \frac{\theta}{1 - \theta}$ |
| [Probability of one Bernoulli outcome](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#lem-bernoulli-pmf) | ${\Pr\mathopen{}\left(Y= y \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \pi^{y} \mathopen{}\left(1 - \pi\right)\mathclose{}^{1 - y}$ |
| [Log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-log-loss) | ${L\mathopen{}\left(y, \pi\right)\mathclose{}} = -y \ln \pi- (1 - y) \ln (1 - \pi)$ |
| Total log loss | $C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = \sum_{i=1}^n{L\mathopen{}\left(y_i, \pi_i\right)\mathclose{}}$ |
| [Gradient of the total log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#thm-logistic-gradient) | $\nabla C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = \sum_{i=1}^n(\pi_i - y_i)\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i$ |
| [Hessian of the total log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#thm-logistic-hessian) | $\nabla^2 C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = \sum_{i=1}^n\pi_i (1 - \pi_i)\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i}^{\top}$ |
| [Newton update](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#thm-logistic-newton-update) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t-1} - {\mathopen{}\left(\nabla^2 C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t-1})\right)\mathclose{}}^{-1} \nabla C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t-1})$ |

Table 2: Logistic regression.

|  |  |
|----|----|
| Power rule | $\frac{d w^k}{d w} = k w^{k-1}$ |
| [Gradient](https://morrison-lab.github.io/lds/chapters/linear-regression-derivation.html#def-gradient) | $\nabla C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = {\mathopen{}\left[\frac{\partial C}{\partial \beta_{1}}, \ldots, \frac{\partial C}{\partial \beta_{p}}\right]\mathclose{}}^{\top}$ |
| [Step size](https://morrison-lab.github.io/lds/chapters/gradient-descent.html#def-learning-rate) | $h > 0$ |
| [Gradient descent](https://morrison-lab.github.io/mds/optimization-gradient-descent.html#def-gradient-descent) update | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t-1} - h \nabla C(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{t-1})$ |

Table 3: Gradient descent.

|  |  |
|----|----|
| Arguments of the logarithm | $a, b > 0$ |
| Log of one | $\ln 1 = 0$ |
| Exponential of zero | $\text{e}^{0} = 1$ |
| Log of an exponential | ${\ln\mathopen{}\left(\text{e}^{s}\right)\mathclose{}} = s$ |
| Exponential of a log | $\text{e}^{\ln a} = a$ |
| Log of a reciprocal | ${\ln\mathopen{}\left(1 / a\right)\mathclose{}} = -\ln a$ |
| Exponential of a negative | $\text{e}^{-s} = 1 / \text{e}^{s}$ |
| Log of a product | ${\ln\mathopen{}\left(a b\right)\mathclose{}} = \ln a + \ln b$ |
| Log of a quotient | ${\ln\mathopen{}\left(a / b\right)\mathclose{}} = \ln a - \ln b$ |
| Log of a power | ${\ln\mathopen{}\left(a^k\right)\mathclose{}} = k \ln a$ |
| Exponential of a sum | $\text{e}^{s + t} = \text{e}^{s} \text{e}^{t}$ |
| Exponential of a difference | $\text{e}^{s - t} = \text{e}^{s} / \text{e}^{t}$ |
| Power of an exponential | $\mathopen{}\left(\text{e}^{s}\right)\mathclose{}^k = \text{e}^{k s}$ |

Table 4: Logarithms and exponentials.

|       | $\text{e}$ | $\text{e}^{-1}$ | $\ln 2$ | $\ln 3$ | $\ln 4$ | $\ln 5$ | $\ln 10$ |
|-------|------------|-----------------|---------|---------|---------|---------|----------|
| Value | $2.718$    | $0.368$         | $0.693$ | $1.099$ | $1.386$ | $1.609$ | $2.303$  |

Table 5: Decimal values of exponentials and logarithms.

|  |  |
|----|----|
| Outcome | $Y= {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon$ |
| [Noise variance](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-noise) | ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$ |
| [Prediction error](https://morrison-lab.github.io/sds/prediction.html#def-prediction-error) | ${{\mathbb{e}\mathopen{}\left(\hat{y}\right)\mathclose{}}}= {\mathopen{}\left(\hat{y} - Y\right)\mathclose{}}$ |
| [Bias](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-bias) | ${\operatorname{Bias}\mathopen{}\left(\hat{y}\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{{\mathbb{e}\mathopen{}\left(\hat{y}\right)\mathclose{}}}\right]\mathclose{}}$ |
| Deviation of the prediction | ${\mathbb{d}\mathopen{}\left(\hat{y}\right)\mathclose{}} = \hat{y}- {{\mathbb{E}_{\mathsf{T}}\mathopen{}\left[\hat{y}\right]\mathclose{}}}$ |
| [Variance](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-variance) | ${\operatorname{Var}\mathopen{}\left(\hat{y}\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{d}\mathopen{}\left(\hat{y}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$ |
| Expected squared error | ${\operatorname{ESE}\mathopen{}\left(x\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{e}\mathopen{}\left(\hat{y}\right)\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}}$ |
| [Expected squared error decomposition](https://morrison-lab.github.io/lds/chapters/big-ideas.html#thm-bias-variance-decomposition) | ${\operatorname{ESE}\mathopen{}\left(x\right)\mathclose{}} = {\mathopen{}\left({\operatorname{Bias}\mathopen{}\left(\hat{y}\right)\mathclose{}}\right)\mathclose{}}^{2} + {\operatorname{Var}\mathopen{}\left(\hat{y}\right)\mathclose{}} + \sigma^2$ |
| [Empirical risk](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-empirical-risk) | ${\hat{R}\mathopen{}\left(m; \mathcal{D}\right)\mathclose{}} = \frac{1}{n}\sum_{i=1}^n{L\mathopen{}\left(y_i, {m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i\right)\mathclose{}}\right)\mathclose{}}$ |
| [Training error](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-training-error) | ${\hat{R}\mathopen{}\left(m; \mathcal{T}\right)\mathclose{}}$ |
| [Test error](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-test-error) | ${\hat{R}\mathopen{}\left(m; \mathcal{D}_{\text{test}}\right)\mathclose{}}$ |
| [Cross-validation estimate](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-cross-validation), equal-size-fold case | $\hat{R}_{k\text{-fold}} = \frac{1}{k} \sum_{j=1}^{k} \operatorname{MSE}_j$ |

Table 6: Generalization.

|  |  |
|----|----|
| [Risk](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-risk) | $R(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = {\mathbb{E}\mathopen{}\left[(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - y)^2\right]\mathclose{}}$ |
| [Sample MSE](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-mse) | ${\operatorname{sMSE}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right)\mathclose{}} = \frac{1}{n} \sum_{i=1}^n(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i) - y_i)^2$ |
| Sample MSE, matrix form | ${\operatorname{sMSE}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right)\mathclose{}} = \frac{1}{n} \mathopen{}\left\lVert\mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}_2^2$ |
| [Gradient of the sample MSE](https://morrison-lab.github.io/lds/chapters/linear-regression-derivation.html#thm-least-squares-gradient) | $\nabla{\operatorname{sMSE}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right)\mathclose{}} = \frac{2}{n} {\mathbf{D}}^{\top} (\mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ |
| [Normal equations](https://morrison-lab.github.io/lds/chapters/linear-regression-derivation.html#thm-normal-equations) | ${\mathbf{D}}^{\top} \mathbf{D} \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}= {\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ |
| Unique solution condition | ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} \neq 0$ |
| Solution | $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}= ({\mathbf{D}}^{\top} \mathbf{D})^{-1} {\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ |
| Fitted values | $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} = \mathbf{D}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ |
| [Residual vector](https://morrison-lab.github.io/lds/chapters/linear-regression.html#def-residual) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\hat{\varepsilon}}}\vphantom{\hat{\varepsilon}}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}$ |

Table 7: Linear regression.

|  |  |
|----|----|
| [Intercept-term trick](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#thm-augmented-vector-affine) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathopen{}\left[1, x_1, \ldots, x_{p}\right]\mathclose{}}^{\top}$ |
| Predictor matrix | $\mathbf{x}= {\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n}\right]\mathclose{}}^{\top} \in \mathbb{R}^{n\times p}$ |
| Design function | $\mathbf{D}(\mathbf{x}) = {\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1), \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})\right]\mathclose{}}^{\top}$ |
| [Design matrix](https://morrison-lab.github.io/lds/chapters/linear-regression.html#def-design-matrix) | $\mathbf{D}= \mathbf{D}(\mathbf{x})$ |
| Design matrix shape | $\mathbf{D}\in \mathbb{R}^{n\times p^{*}}$ |
| Coefficient vector shape | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^{p^{*}}$ |
| Predictions | $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} = \mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |

Table 8: Design matrix.

|  |  |
|----|----|
| [Feature map](https://morrison-lab.github.io/lds/chapters/feature-expansion.html#def-feature-expansion) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}: \mathbb{R}^{p} \to \mathbb{R}^{p^{*}}$ |
| [Linear model in the features](https://morrison-lab.github.io/lds/chapters/linear-functions.html#def-linear-model) | ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ |
| Monomial | $m(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \prod_{j=1}^{p} x_j^{a_j}$ |
| Monomial degree bound | $\sum_{j=1}^{p} a_j \le d$ |

Table 9: Feature expansion.

|  |  |
|----|----|
| [Linear form](https://morrison-lab.github.io/mds/vector-calculus.html#cor-deriv-lincom-tp) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ |
| [Squared norm](https://morrison-lab.github.io/mds/vector-calculus.html#cor-deriv-normsq) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = 2 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |
| [Matrix-vector product](https://morrison-lab.github.io/mds/vector-calculus.html#thm-deriv-matrix-vector), constant $\mathbf{A}$ | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} (\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) = (\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) {\mathbf{A}}^{\top}$ |
| Special case $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} (\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = {\mathbf{A}}^{\top}$ |
| Next rule needs $\mathbf{S}$ symmetric | $\mathbf{S} = {\mathbf{S}}^{\top}$ |
| [Quadratic form](https://morrison-lab.github.io/mds/vector-calculus.html#cor-quadratic-form-symmetric) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = 2 \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |

Table 10: Vector calculus.

|  |  |
|----|----|
| Matrix product shape | $(a \times b)(b \times c) \to a \times c$ |
| [Transpose](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-transpose) shape | $a \times b \to b \times a$ |
| [Dot product](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-dot-product) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} = \sum_{i=1}^nx_i y_i$ |
| [Sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) | ${\bar{y}} = \frac{1}{n} \sum_{i=1}^ny_i$ |
| Sum rule | $\frac{d }{d w} \sum_{i=1}^nu_i = \sum_{i=1}^n\frac{d u_i}{d w}$ |
| [Chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) | $\frac{d h(u)}{d w} = \frac{d h(u)}{d u} \, \frac{d u}{d w}$ |
| Minimum: [first derivative is zero](https://morrison-lab.github.io/mds/optimization-critical-points.html#thm-fermat) | $\frac{\partial \hat{R}}{\partial w} = 0$ |
| Minimum: second derivative is positive | $\frac{\partial^2 \hat{R}}{\partial w^2} > 0$ |

Table 11: Shapes and calculus.

Back to top
