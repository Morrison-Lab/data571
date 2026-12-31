# Midterm 1 note sheet

Code

[Download the PDF](midterm1-note-sheet.pdf)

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

Table 1: Generalization.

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

Table 2: Linear regression.

|  |  |
|----|----|
| [Intercept-term trick](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#thm-augmented-vector-affine) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathopen{}\left[1, x_1, \ldots, x_{p}\right]\mathclose{}}^{\top}$ |
| Predictor matrix | $\mathbf{x}= {\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n}\right]\mathclose{}}^{\top} \in \mathbb{R}^{n\times p}$ |
| Design function | $\mathbf{D}(\mathbf{x}) = {\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1), \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})\right]\mathclose{}}^{\top}$ |
| [Design matrix](https://morrison-lab.github.io/lds/chapters/linear-regression.html#def-design-matrix) | $\mathbf{D}= \mathbf{D}(\mathbf{x})$ |
| Design matrix shape | $\mathbf{D}\in \mathbb{R}^{n\times p^{*}}$ |
| Coefficient vector shape | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^{p^{*}}$ |
| Predictions | $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} = \mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |

Table 3: Design matrix.

|  |  |
|----|----|
| [Feature map](https://morrison-lab.github.io/lds/chapters/feature-expansion.html#def-feature-expansion) | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}: \mathbb{R}^{p} \to \mathbb{R}^{p^{*}}$ |
| [Linear model in the features](https://morrison-lab.github.io/lds/chapters/linear-functions.html#def-linear-model) | ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{D}}\vphantom{D}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ |
| Monomial | $m(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \prod_{j=1}^{p} x_j^{a_j}$ |
| Monomial degree bound | $\sum_{j=1}^{p} a_j \le d$ |

Table 4: Feature expansion.

|  |  |
|----|----|
| [Linear form](https://morrison-lab.github.io/mds/vector-calculus.html#cor-deriv-lincom-tp) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ |
| [Squared norm](https://morrison-lab.github.io/mds/vector-calculus.html#cor-deriv-normsq) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = 2 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |
| [Matrix-vector product](https://morrison-lab.github.io/mds/vector-calculus.html#thm-deriv-matrix-vector), constant $\mathbf{A}$ | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} (\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) = (\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) {\mathbf{A}}^{\top}$ |
| Special case $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} (\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = {\mathbf{A}}^{\top}$ |
| Next rule needs $\mathbf{S}$ symmetric | $\mathbf{S} = {\mathbf{S}}^{\top}$ |
| [Quadratic form](https://morrison-lab.github.io/mds/vector-calculus.html#cor-quadratic-form-symmetric) | $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} = 2 \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |

Table 5: Vector calculus.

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

Table 6: Shapes and calculus.

Back to top
