# Midterm 3 note sheet

Code

[Download the PDF](midterm3-note-sheet.pdf)

|  |  |
|----|----|
| [Generative classifier](https://morrison-lab.github.io/lds/chapters/generative-classifiers.html#def-generative-classifier) prediction | $\arg \max_k \pi_k f_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ |
| Class prior | $\pi_k$ |
| Class density | $f_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ |
| [Class posterior](https://morrison-lab.github.io/lds/chapters/generative-classifiers.html#thm-bayes-rule-classifier) | ${\Pr\mathopen{}\left(Y= k \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \frac{\pi_k f_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}{\sum_{l=1}^{K} \pi_l f_l(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}$ |
| [Normal density](https://morrison-lab.github.io/pds/random-variables.html#def-normal) of one feature | $f(x) = \frac{1}{\sqrt{2 \pi \sigma^2}} {\operatorname{exp}\mathopen{}\left\{-\frac{(x - \mu)^2}{2 \sigma^2}\right\}\mathclose{}}$ |
| [LDA](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#def-lda) model | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= k \sim {\operatorname{N}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k, \Sigma\right)\mathclose{}}$ |
| [Linear discriminant function](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#def-lda-discriminant-function) | $\delta_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} {\mathopen{}\left(\Sigma\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k - \frac12 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k}^{\top} {\mathopen{}\left(\Sigma\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k + \ln \pi_k$ |
| [QDA](https://morrison-lab.github.io/lds/chapters/quadratic-discriminant-analysis.html#def-qda) model | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= k \sim {\operatorname{N}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k, \Sigma_k\right)\mathclose{}}$ |
| [Quadratic discriminant function](https://morrison-lab.github.io/lds/chapters/quadratic-discriminant-analysis.html#def-qda-discriminant-function) | $\delta_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -\frac12 \ln \mathopen{}\left|\Sigma_k\right|\mathclose{} - \frac12 {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k)}^{\top} {\mathopen{}\left(\Sigma_k\right)\mathclose{}}^{-1} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_k) + \ln \pi_k$ |
| Discriminant prediction | $\arg \max_k \delta_k(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ |
| [Two-class LDA posterior](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#thm-lda-log-odds) | ${\Pr\mathopen{}\left(Y= 1 \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\operatorname{expit}\mathopen{}\left(\beta_{0} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ |
| Its slope vector | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= {\mathopen{}\left(\Sigma\right)\mathclose{}}^{-1}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_0)$ |
| Its intercept term | $\beta_{0} = \ln \frac{\pi_1}{\pi_0} - \frac12 {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_0)}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ |
| [Logistic function](https://morrison-lab.github.io/mcs/functions.html#def-logistic-function) | ${\operatorname{expit}\mathopen{}\left(z\right)\mathclose{}} = \frac{1}{1 + \text{e}^{-z}}$ |
| Probability to [log odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) | $\pi\underset{\xleftarrow[\omega/ (1 + \omega)]{}}{\xrightarrow{\pi/ (1 - \pi)}} \omega\underset{\xleftarrow[\text{e}^{\eta}]{}}{\xrightarrow{\ln \omega}} \eta$ |
| Estimated prior | $\hat\pi_k = n_k / n$ |
| Estimated class mean | $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}_k = \frac{1}{n_k} \sum_{i : y_i = k} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i$ |
| Estimated shared covariance | $\hat \Sigma= \frac{1}{n - K} \sum_{k=1}^{K}\sum_{i : y_i = k} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i - \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}_k) {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i - \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}_k)}^{\top}$ |

Table 1: Discriminant analysis.

|  |  |
|----|----|
| [Mean squared error](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-mse) | $\frac1n \sum_{i=1}^n(y_i - \hat y_i)^2$ |
| $K$-fold cross-validation estimate | $\frac1K \sum_{k=1}^{K} \text{error}_k$ |
| Error of one fit | $\text{error}_k = \text{error on fold } k \text{ of the fit to the other } K - 1 \text{ folds}$ |
| Training points per fit | $\frac{K - 1}{K} n$ |
| [Leave-one-out cross-validation](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-leave-one-out-cross-validation) | $K = n$ |

Table 2: Model selection.

|  |  |
|----|----|
| [Ridge regression](https://morrison-lab.github.io/lds/chapters/regularization.html#ridge-regression) objective | $\mathopen{}\left\lVert\mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}^2 + \lambda\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right\rVert\mathclose{}^2$ |
| Ridge minimizer | $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\text{ridge}} = {\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D} + \lambda\mathbb{I}\right)\mathclose{}}^{-1} {\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ |
| [Lasso](https://morrison-lab.github.io/lds/chapters/regularization.html#sec-lasso) objective | $\mathopen{}\left\lVert\mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}^2 + \lambda\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right\rVert\mathclose{}_1$ |
| Lasso penalty norm | $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right\rVert\mathclose{}_1 = \sum_j \mathopen{}\left|\beta_{j}\right|\mathclose{}$ |
| [Soft-thresholding operator](https://morrison-lab.github.io/lds/chapters/regularization.html#def-soft-threshold) | $S_\tau(z) = \operatorname{sign}(z) {\max\mathopen{}\left(\mathopen{}\left|z\right|\mathclose{} - \tau, 0\right)\mathclose{}}$ |
| Inverse of a 2-by-2 matrix | ${\mathopen{}\left(\begin{bmatrix}a & b \\ c & d\end{bmatrix}\right)\mathclose{}}^{-1} = \frac{1}{a d - b c} \begin{bmatrix}d & -b \\ -c & a\end{bmatrix}$ |

Table 3: Regularization.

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

|  | $\text{e}$ | $\text{e}^{-1}$ | $\text{e}^{-2}$ | $\ln 2$ | $\ln 3$ | $\ln 4$ | $\ln 5$ | $\ln 10$ |
|----|----|----|----|----|----|----|----|----|
| Value | $2.718$ | $0.368$ | $0.135$ | $0.693$ | $1.099$ | $1.386$ | $1.609$ | $2.303$ |

Table 5: Decimal values of exponentials and logarithms.

Back to top
