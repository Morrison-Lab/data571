# Study Guide

Code

Published

Last modified: 2026-12-31 07:44:28 (PST)

Below are specific criteria you can use to focus your studying. They cover many of the major points, but they *are not guaranteed to be exhaustive*.

Each module lists its outcomes, followed by tasks you should be able to do to check your understanding. The modules are numbered and ordered as the course’s Canvas modules are, and cover what the [calendar](../chapters/calendar.llms.md)’s lectures cover. Outcomes about topics that the calendar lists as [optional reading](../chapters/calendar.llms.md#optional-reading) are optional too, and the last group of modules, on optional reading, is entirely optional.

Where the notes have a matching chapter, a link under the module heading points to it.

# M0: Prerequisites

## Outcomes

- [A basic understanding of gradients](https://morrison-lab.github.io/lds/chapters/math-prereqs.html#sec-gradients)
- [An understanding of linear functions and inner products](https://morrison-lab.github.io/lds/chapters/math-prereqs.html#sec-linear-functions)
- A basic understanding of [hyperplanes and half spaces](https://morrison-lab.github.io/mds/linear-algebra-matrices.html#def-hyperplane)
- A basic understanding of [joint, marginal and conditional probabilities](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution)
- A basic understanding of [the law of total probability](https://morrison-lab.github.io/pds/probability-basics.html#thm-total-prob), [the chain rule of probability](https://morrison-lab.github.io/pds/probability-basics.html#thm-law-conditional-prob), and [Bayes’ rule](https://morrison-lab.github.io/pds/probability-basics.html#thm-bayes)
- A basic understanding of [independent and conditionally independent variables](https://morrison-lab.github.io/pds/independence.html#def-indpt)

## To check your understanding, you should be able to…

- [Compute simple gradients](https://morrison-lab.github.io/lds/chapters/math-prereqs.html#sec-gradients)
- [Identify the shapes of gradients](https://morrison-lab.github.io/mds/vector-calculus.html#sec-gradient-shape)
- Reason about the relative [inner products between pairs of vectors](https://morrison-lab.github.io/lds/chapters/math-prereqs.html#sec-linear-functions)
- Determine if two probability expressions are greater, less than, or equal
- Demonstrate the equivalence of two probability expressions
- Relate the [dimension](https://morrison-lab.github.io/mds/linear-algebra-subspaces.html#def-dimension) of a [hyperplane](https://morrison-lab.github.io/mds/linear-algebra-matrices.html#def-hyperplane) to that of the two [half-spaces](https://morrison-lab.github.io/mds/linear-algebra-affine-subspaces.html#def-half-space) it divides $\mathbb{R}^p$ into
- Demonstrate the use of the law of total probability, the chain rule of probability, and Bayes’ rule

# M1: Course Overview

See [Course Overview](https://morrison-lab.github.io/lds/chapters/course-overview.html) and [Anatomy of a Learning Problem](https://morrison-lab.github.io/lds/chapters/anatomy.html).

## Outcomes

- An understanding of [what machine learning is](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-machine-learning), and of [learning from experience](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-learning-etp) $E$ at tasks $T$ as measured by $P$
- An understanding of why some tasks call for [learning rules from data](https://morrison-lab.github.io/lds/chapters/course-overview.html#letting-the-data-choose-the-rule) rather than [writing them by hand](https://morrison-lab.github.io/lds/chapters/course-overview.html#writing-the-rules-by-hand)
- A basic understanding of how machine learning relates to [artificial intelligence and deep learning](https://morrison-lab.github.io/lds/chapters/course-overview.html#ai-ml-and-deep-learning) and to [statistics](https://morrison-lab.github.io/lds/chapters/course-overview.html#machine-learning-and-statistics)
- An understanding of the difference between [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-prediction) and [inference](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-inference)
- An understanding of the parts of a learning problem: [training data](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-training-data), a [learning algorithm](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-learning-algorithm), [training](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-training) and the [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model) it produces
- A basic understanding of [structured](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-structured-data) and [unstructured data](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-unstructured-data)

## To check your understanding, you should be able to…

- Name the experience $E$, task $T$ and performance measure $P$ of a learning problem from its description.
- Explain when learning a rule from data is a better choice than writing it by hand.
- Classify a question about data as prediction or inference.
- Describe one example’s [features](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-feature) as a [feature vector](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-feature-vector).
- [Compute the sample mean squared error (sMSE)](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-mse) of a [fitted model](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-fitted-model) on a few examples by hand.

# M2: Linear Regression

See [Linear Regression](https://morrison-lab.github.io/lds/chapters/linear-regression.html).

## Outcomes

- [An understanding of the regression problem](https://morrison-lab.github.io/lds/chapters/linear-regression.html#sec-regression)

## To check your understanding, you should be able to…

- [Explain what it means for a function to be convex,](https://morrison-lab.github.io/mds/optimization-convexity.html#cor-convex-stationary) and what convexity implies for optimization
- State the equation for ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ for [linear regression](https://morrison-lab.github.io/lds/chapters/linear-regression.html), and identify and count its [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model) [parameters](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-parameter)
- [State the equation for sample mean squared error (sMSE),](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-mse) and reason about its properties
- [Give the dimensions of the design matrix](https://morrison-lab.github.io/lds/chapters/linear-regression.html#setting-up-the-design-matrix) $\mathbf{D}$, the coefficient vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$, and the products ${\mathbf{D}}^{\top} \mathbf{D}$ and ${\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, from the number of examples and the number of features
- [State the normal equations](https://morrison-lab.github.io/lds/chapters/linear-regression-derivation.html#the-normal-equations), and use them to reason about the residuals of a least squares fit
- [Compute the slope](https://morrison-lab.github.io/lds/chapters/linear-regression-derivation.html#the-normal-equations) $\hat{\beta}_{x}$ and the intercept term $\hat{\beta}_{0}$ of a simple linear regression from the sample means, variance and covariance of a data set, then use the fitted line to predict an output and compute a residual

# M3: ML Fundamentals

See the page [A First Model, End to End](https://morrison-lab.github.io/lds/chapters/first-model.html), the page [Noise](https://morrison-lab.github.io/lds/chapters/noise.html), the page [Generalization](https://morrison-lab.github.io/lds/chapters/generalization.html), the page [The Bias-Variance Decomposition](https://morrison-lab.github.io/lds/chapters/bias-variance.html), and [Kinds of Learning Problems and Features](https://morrison-lab.github.io/lds/chapters/learning-problems.html).

## Outcomes

- An understanding of the overall machine learning framework, and [the prediction function](https://morrison-lab.github.io/lds/chapters/big-ideas.html#sec-anatomy) ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ in particular
- An understanding of [loss, risk and empirical risk](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-risk)
- A basic understanding of the [kinds of machine learning problem](https://morrison-lab.github.io/lds/chapters/learning-problems.html#sec-kinds-of-problem) (e.g. clustering, classification, regression, ranking, sequence labeling, structured prediction, etc.)
- A basic understanding of [input features and feature vectors](https://morrison-lab.github.io/lds/chapters/learning-problems.html#sec-features), [including “one-hot” representations](https://morrison-lab.github.io/lds/chapters/learning-problems.html#def-one-hot-encoding) and [normalization techniques](https://morrison-lab.github.io/lds/chapters/learning-problems.html#feature-scaling)
- An understanding of the issues of [overfitting, underfitting,](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-overfitting) [generalization, regularization,](https://morrison-lab.github.io/lds/chapters/generalization.html#sec-generalization) [estimation](https://morrison-lab.github.io/sds/estimation.html#def-estimate) [bias](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-bias) and [variance](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-variance), and [residual variance](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-residual-variance)
- A basic understanding of training scenarios: [supervised, unsupervised and semi-supervised](https://morrison-lab.github.io/lds/chapters/learning-problems.html#supervised-unsupervised-and-in-between)
- A basic understanding of the distinction between [probabilistic and non-probabilistic models,](https://morrison-lab.github.io/lds/chapters/learning-problems.html#probabilistic-and-non-probabilistic-models) and between [generative and discriminative ones](https://morrison-lab.github.io/lds/chapters/learning-problems.html#def-generative-model)
- An understanding of the role of [training, validation and test sets](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#splitting-the-data)

## To check your understanding, you should be able to…

- [Predict which of two models is more likely to overfit or underfit.](https://morrison-lab.github.io/lds/chapters/generalization.html#sec-generalization)
- Define key characteristics (e.g. supervised, probabilistic).
- Identify key characteristics from a problem description.
- [Explain the role of the train, validation and test sets.](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#splitting-the-data)
- [Compare the expected empirical risk vs true risk](https://morrison-lab.github.io/lds/chapters/generalization.html#sec-generalization) for two models.
- [Represent categorical variables as one-hot vectors.](https://morrison-lab.github.io/lds/chapters/learning-problems.html#categorical-features)

# M4: Classification and Logistic Regression

See the [Logistic Regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html) page, the [Gradient Descent](https://morrison-lab.github.io/lds/chapters/gradient-descent.html) page and the [Discriminant Analysis](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html) page.

## Outcomes

- [An understanding of the classification problem](https://morrison-lab.github.io/lds/chapters/classification-problems.html#predicting-a-category)
- A basic understanding of [decision boundaries and decision regions](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#where-the-boundary-is)
- An understanding of [the logistic sigmoid](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#from-a-line-to-a-probability)
- An understanding of [maximum likelihood estimation](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#fitting-the-model-by-maximum-likelihood) and of the [cross entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#fitting-the-model-by-maximum-likelihood) it gives [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression)
- An understanding of [Newton’s method](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#newtons-method) and of [when the coefficients diverge](https://morrison-lab.github.io/lds/chapters/logistic-regression-separation.html#when-the-coefficients-diverge)
- [An understanding of gradients and how they relate to optimization](https://morrison-lab.github.io/lds/chapters/gradient-descent.html#the-descent-direction)
- [An understanding of the softmax function](https://morrison-lab.github.io/lds/chapters/multiclass-logistic-regression.html#sec-multiclass)
- An understanding of [multivariate Gaussian distributions](https://morrison-lab.github.io/pds/distributions.html#def-mvn), which [discriminant analysis](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html) uses
- An understanding of [generative classifiers, class priors and the Bayes classifier](https://morrison-lab.github.io/lds/chapters/generative-classifiers.html)
- An understanding of [linear discriminant analysis (LDA)](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#the-lda-classifier) and [quadratic discriminant analysis (QDA)](https://morrison-lab.github.io/lds/chapters/quadratic-discriminant-analysis.html), and of how their assumptions about the class covariance matrices differ

## To check your understanding, you should be able to…

- [Show how the softmax function transforms vectors](https://morrison-lab.github.io/lds/chapters/multiclass-logistic-regression.html#sec-multiclass) (know the definition, but also show qualitatively how different vectors are transformed by the softmax function)
- [Show how the shape of the logistic regression model changes](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#interpreting-the-coefficients) depending on the parameters
- [Sketch the decision boundary and decision regions](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#where-the-boundary-is) for a logistic regression classifier
- Reason about the relative probabilities a logistic regression model would assign to different points
- [Explain the gradient descent algorithm,](https://morrison-lab.github.io/lds/chapters/gradient-descent.html#the-algorithm) including what role the gradients play, for training a linear model
- State the equation for ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ for logistic regression, and identify and count its [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model) [parameters](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-parameter)
- [State the equation for cross entropy loss,](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#fitting-the-model-by-maximum-likelihood) and reason about its properties
- Analyze and anticipate the shape and properties of a [multivariate Gaussian distribution](https://morrison-lab.github.io/pds/distributions.html#def-mvn) as a function of its [mean vector](https://morrison-lab.github.io/pds/expectation.html#def-expectation-matrix) and [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x)
- [Estimate the class priors](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#the-lda-classifier) $\hat{\pi}_k$, the class mean vectors $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}_k$ and the shared covariance matrix $\hat{\Sigma}$ of an LDA model from a small training set
- [Compute the linear discriminant function of each class at a point](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#linear-discriminant-analysis), and classify the point with it
- [Describe how changing a class prior, a class mean or the shared covariance matrix](https://morrison-lab.github.io/lds/chapters/discriminant-analysis.html#posterior-probabilities) moves the boundary between two classes, where the LDA log-odds equal zero
- [Explain why QDA decision boundaries are quadric surfaces](https://morrison-lab.github.io/lds/chapters/quadratic-discriminant-analysis.html), and [count the free parameters of LDA and QDA](https://morrison-lab.github.io/lds/chapters/comparing-classifiers.html)

## Optional: more than two classes

The calendar lists [more than two classes](../chapters/calendar.llms.md#optional-reading) as optional reading, apart from the softmax function, which the [neural network](https://morrison-lab.github.io/lds/chapters/neural-nets.html#def-fully-connected) lectures use and which this module requires above.

- Explain how the probabilities given by a [multinomial logistic regression model](https://morrison-lab.github.io/lds/chapters/multiclass-logistic-regression.html#sec-multiclass) relate to the model parameters
- State the equation for ${m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ for multinomial [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression), and identify and count its [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model) [parameters](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-parameter)

# M5: Performance Metrics

See [Metrics](https://morrison-lab.github.io/lds/chapters/metrics.html).

## Outcomes

- An understanding of [common performance metrics](https://morrison-lab.github.io/lds/chapters/metrics.html#metrics-overview) for classification, detection and regression

## To check your understanding, you should be able to…

- [Identify metrics with certain properties](https://morrison-lab.github.io/lds/chapters/metrics.html#metrics-overview) (e.g. differentiability)
- Identify metrics for certain tasks (e.g. detection)
- [Compute and explain confusion matrices](https://morrison-lab.github.io/lds/chapters/metrics.html#classification-and-detection) (multiclass and binary)
- Create binary detection confusion matrices from multiclass confusion matrices
- Describe how the metrics typically relate to each other (e.g. monotonic, inversely proportional)
- Anticipate the effects of changing the [detection threshold](https://morrison-lab.github.io/lds/chapters/metrics.html#receiver-operating-characteristic-curve-and-auc-roc-detection-only) on true and false positives and negatives
- Anticipate the effects of increasing or decreasing true and false positives and negatives when keeping all other values constant
- Identify the circumstances and model behaviors that lead to high or low performance under the various metrics
- Compute metrics numerically in simple cases

# M6: Regularization and Model Selection

See the [Subset Selection](https://morrison-lab.github.io/lds/chapters/subset-selection.html) page, the [Regularization](https://morrison-lab.github.io/lds/chapters/regularization.html) page and the [Model Selection](https://morrison-lab.github.io/lds/chapters/model-selection.html) page.

## Outcomes

- An understanding of [why we regularize](https://morrison-lab.github.io/lds/chapters/regularization.html#why-regularize)
- An understanding of [ridge regression](https://morrison-lab.github.io/lds/chapters/regularization.html#ridge-regression) and [the lasso](https://morrison-lab.github.io/lds/chapters/regularization.html#sec-lasso)
- An understanding of [hyperparameters](https://morrison-lab.github.io/lds/chapters/model-selection.html#sec-hyperparameters) and why [training risk cannot choose the model](https://morrison-lab.github.io/lds/chapters/model-selection.html#sec-training-risk)

## To check your understanding, you should be able to…

- Explain how a [regularization](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-regularization) penalty trades [training](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-training) [risk](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-risk) against [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model) complexity.
- Compare the effects of the ridge and lasso penalties on a [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-model)’s [coefficients](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-parameter).
- Explain how to tune a hyperparameter by [cross-validation](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-cross-validation).
- [For](https://morrison-lab.github.io/lds/chapters/resampling.html#sec-kfold-cv) $k$-fold cross-validation on $n$ examples, count the models fitted for each candidate hyperparameter value, and the training and held-out examples in each fold.

# M7: Support Vector Machines and Kernel Methods

See [Support Vector Machines](https://morrison-lab.github.io/lds/chapters/svms.html).

The calendar lists [this whole module](../chapters/calendar.llms.md#optional-reading) as optional reading this term, so everything in it is optional.

## Outcomes

- A thorough understanding of [optimal hyperplanes](https://morrison-lab.github.io/lds/chapters/svms.html#def-max-margin-hyperplane)
- An understanding of [the concept of margin](https://morrison-lab.github.io/lds/chapters/svms.html#def-margin)
- A basic understanding of the [primal and dual forms](https://morrison-lab.github.io/lds/chapters/svms.html#def-hard-margin-primal) of support vector machine (SVM) training
- An understanding of [soft-margin classifiers](https://morrison-lab.github.io/lds/chapters/svms-soft-margin.html#def-slack-variable)
- An understanding of [kernels and how they allow non-linear classification](https://morrison-lab.github.io/lds/chapters/svms-kernels.html#def-kernel-function)

## To check your understanding, you should be able to…

- [Define the concept of the margin of a hyperplane,](https://morrison-lab.github.io/lds/chapters/svms.html#def-margin) and explain why we might want to maximize it.
- Visually identify the margin of a hyperplane, and sketch the hyperplane with maximum margin.
- Identify when adding or removing training data points will change the optimal SVM hyperplane.
- [Define and visually identify support vectors.](https://morrison-lab.github.io/lds/chapters/svms.html#def-support-vector)
- Given some information about a problem, explain whether a support vector machine is a good fit for it.
- [Describe what slack variables are](https://morrison-lab.github.io/lds/chapters/svms-soft-margin.html#def-slack-variable) and why they are needed.
- Explain the relationship between slack variables and the margin.
- Visually identify the slack variable values given points, a hyperplane and its margin.
- Describe how the hyper-parameter $C$ (in $C$-SVM) relates to the margin.
- [Explain what a kernel is,](https://morrison-lab.github.io/lds/chapters/svms-kernels.html#def-kernel-function) and how the “kernel trick” allows SVMs to do non-linear classification.
- [Mathematically define the polynomial kernel](https://morrison-lab.github.io/lds/chapters/svms-kernels.html#non-linear-svms-the-kernel-trick) and the [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) radial basis function kernel. Explain how the hyper-parameter for the polynomial kernel will affect the bias and variance.
- Reason about kernels as notions of similarity between points, and compare similarities under different kernels.
- Explain how, when and why you might use the parametric or non-parametric versions of SVMs.

## Optional: multiclass SVMs and the ν-SVM

The calendar lists [multiclass SVMs and the](../chapters/calendar.llms.md#optional-reading) $\nu$-SVM as optional reading.

- An understanding of the common ways to perform [multiclass classification](https://morrison-lab.github.io/lds/chapters/svms-kernels.html#def-one-versus-rest) with SVMs
- [Explain how one-vs-one and one-vs-rest](https://morrison-lab.github.io/lds/chapters/svms-kernels.html#def-one-versus-one) accomplish multiclass classification, and what the pros and cons of those two techniques are.
- Describe how $\nu$ (in $\nu$-SVM) relates to the margin and the number of support vectors.

# M8: Neural Networks and Backpropagation

See [Neural Networks](https://morrison-lab.github.io/lds/chapters/neural-nets.html) and [Backpropagation](https://morrison-lab.github.io/lds/chapters/backpropagation.html).

## Outcomes

- A basic understanding of [polynomial feature transformation](https://morrison-lab.github.io/lds/chapters/basis-expansion.html#basis-expansion) (and its limitations)
- An understanding of [how neural networks relate to logistic regression](https://morrison-lab.github.io/lds/chapters/neural-nets.html#sec-learning-the-features)
- An understanding of [neural network architecture](https://morrison-lab.github.io/lds/chapters/neural-nets.html#sec-depth-and-width) (layers, weights, diagrams, hyper-parameters, etc.)
- A thorough understanding of how neural networks can compute [basic logical operations](https://morrison-lab.github.io/lds/chapters/neural-nets.html#what-a-hidden-unit-can-do)
- A basic understanding of the [theoretical representational power](https://morrison-lab.github.io/lds/chapters/neural-nets.html#universal-approximation) of neural networks
- A basic understanding of [neural network training](https://morrison-lab.github.io/lds/chapters/backpropagation.html) (back propagation and stochastic gradients)
- An understanding of the [activation and loss functions](https://morrison-lab.github.io/lds/chapters/neural-nets.html#choosing-an-objective) appropriate for classification and regression
- A basic understanding of the effect of [minibatch size on stochastic gradient descent (SGD)](https://morrison-lab.github.io/lds/chapters/gradient-descent.html#minibatches)

## To check your understanding, you should be able to…

- List the [three major approaches to doing non-linear classification,](https://morrison-lab.github.io/lds/chapters/basis-expansion.html#when-a-line-is-not-enough) give an example classifier that works with each strategy, and list one pro and one con for each strategy.
- Sketch to illustrate how [explicit basis expansion](https://morrison-lab.github.io/lds/chapters/feature-expansion.html#def-feature-expansion) followed by linear classification can yield non-linear classification in the original input space.
- [Define the neural network model as an equation](https://morrison-lab.github.io/lds/chapters/neural-nets.html#sec-learning-the-features) relating the input to output.
- Explain how a neural network can be interpreted as a learned feature transformation followed by a linear model.
- Explain what aspects of a neural network might differ when the network is being used for classification vs regression.
- List some of the [common non-linear activation functions](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html#sec-choosing-nonlinearity) and describe their properties.
- Explain what a [“bottleneck” layer](https://morrison-lab.github.io/lds/chapters/neural-nets.html#sec-depth-and-width) is and when it might be used.
- [Design logistic nodes to implement specific logical functions,](https://morrison-lab.github.io/lds/chapters/neural-nets.html#what-a-hidden-unit-can-do) and be able to identify when a logical function can or cannot be implemented with a linear model.
- [Describe the representational power of neural networks:](https://morrison-lab.github.io/lds/chapters/neural-nets.html#universal-approximation) what functions can they approximate?
- Explain why [deep models may be superior to shallow ones](https://morrison-lab.github.io/lds/chapters/neural-nets.html#sec-depth-and-width) for certain problems.
- [Explain what “backpropagation” is](https://morrison-lab.github.io/lds/chapters/backpropagation.html#the-algorithm) and how it is used to train a neural network.
- Explain why [deep models may be more difficult to train](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html#sec-depth-cost) than shallow ones.
- Explain how the behavior of [stochastic gradient descent](https://morrison-lab.github.io/lds/chapters/gradient-descent.html#minibatches) might change as you vary the minibatch size.

# M9: ML Experimentation

See [Machine Learning Experimentation](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html).

## Outcomes

- An understanding of the [ML experimentation terminology](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#sec-blueprint) we have adopted in class
- A basic understanding of data concepts such as [benchmarks and synthetic data](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#acquiring-the-data)
- An understanding of the issues related to [splitting data](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#splitting-the-data) into train, validation and [test sets](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-test-set)
- An understanding of considerations for [normalizing data](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#preprocessing-the-data), including cyclical encodings
- An understanding of the role of [baselines](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#picking-baselines), common baseline strategies, and considerations for selecting baselines
- A basic understanding of [hyperparameter search strategies](https://morrison-lab.github.io/lds/chapters/model-selection.html#searching-the-grid)
- An understanding of [the training loop](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#training), including order of operations and early stopping
- A basic understanding of results and analyses, including [ablation studies](https://morrison-lab.github.io/lds/chapters/ml-experimentation.html#analyses)

# M10: Clustering

See [Unsupervised Learning](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html).

## Outcomes

- [An understanding of the clustering problem](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#clustering-overview)
- An understanding of unsupervised learning
- A thorough understanding of the $k$-means algorithm

## To check your understanding, you should be able to…

- Analyze and anticipate the clustering [behavior of the](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#how-k-means-behaves) $k$-means algorithm.

## Optional: hierarchical (agglomerative) clustering, fitting multivariate Gaussians and mixture models

Apart from the [clustering overview](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#clustering-overview) and $k$-means, the calendar lists the [unsupervised learning](../chapters/calendar.llms.md#optional-reading) material as optional reading. The [multivariate Gaussian distribution](https://morrison-lab.github.io/pds/distributions.html#def-mvn) itself is required, and [M4](#m4-classification-and-logistic-regression) lists it.

- An understanding of [agglomerative clustering](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#sec-hierarchical-clustering)
- A basic understanding of [mixture models](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#mixture-models)
- An understanding of [Gaussian mixture models (GMMs)](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#sec-gmm)
- Analyze and anticipate the clustering behavior of agglomerative clustering with different cluster distance metrics (single link, complete link, etc.).
- Identify, define, and describe the role and properties of the various parameters in a GMM.
- Compare [Mahalanobis distances](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#the-normal-and-multivariate-normal-distributions) between points, and explain how that relates to multivariate Gaussian distributions.
- Explain the objective and closed-form solution to the [maximum likelihood estimation problem](https://morrison-lab.github.io/lds/chapters/unsupervised-learning.html#fitting-an-mvn-distribution).
- Identify cases where mixture models would be better suited to density estimation than single Gaussians.

# M11: Ethics

See [Ethics and Fairness](https://morrison-lab.github.io/lds/chapters/ethics.html).

# Optional reading

The calendar’s lectures skip the modules below, so everything in them is optional. The calendar’s [optional reading](../chapters/calendar.llms.md#optional-reading) list names the skipped parts of the other chapters.

# O1: Machine Learning Theory

See [Machine Learning Theory](https://morrison-lab.github.io/lds/chapters/theory.html).

## Outcomes

- A basic understanding of the [Bayes decision rule and Bayes risk](https://morrison-lab.github.io/lds/chapters/theory.html#bayes-decision-theory-and-bayes-error)
- A basic understanding of [zero-one loss and Bayes error](https://morrison-lab.github.io/lds/chapters/theory.html#bayes-decision-theory-and-bayes-error)
- A basic understanding of the [curse of dimensionality](https://morrison-lab.github.io/lds/chapters/theory.html#curse-of-dimensionality)
- A basic understanding of the [No Free Lunch Theorem](https://morrison-lab.github.io/lds/chapters/theory.html#no-free-lunch-theorem)
- A basic understanding of the [Ugly Duckling Theorem](https://morrison-lab.github.io/lds/chapters/theory.html#ugly-duckling-theorem)

## To check your understanding, you should be able to…

- Define the Bayes decision rule and Bayes risk.
- Explain how Bayes risk informs our expectation of classifier performance.
- Explain how Bayes risk relates to Bayes error (including when and why they might differ).
- Explain how zero-one loss relates to Bayes error, and when you might prefer to use zero-one loss.
- Illustrate reducible error, Bayes error and [residual variance](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-residual-variance) visually.
- Explain the “loophole” that allows us to reduce the Bayes error and the residual variance: each is irreducible only given the [inputs](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-feature-vector).
- Explain the consequences of the curse of dimensionality, and how it affects machine learning.
- Explain what the No Free Lunch Theorem means for machine learning.
- Explain what the Ugly Duckling Theorem means for machine learning.

# O2: Non-Parametric Models and Ensembles

See [Non-Parametric Models](https://morrison-lab.github.io/lds/chapters/non-parametric-models.html), [Splines](https://morrison-lab.github.io/lds/chapters/splines.html), [Generalized Additive Models](https://morrison-lab.github.io/lds/chapters/additive-models.html) and [Ensemble Methods](https://morrison-lab.github.io/lds/chapters/ensembles.html).

# O3: Further Methods

See [Gaussian Processes](https://morrison-lab.github.io/lds/chapters/gaussian-processes.html), [Convolutional and Recurrent Networks](https://morrison-lab.github.io/lds/chapters/cnn-rnn.html), and [Semi-Supervised Learning](https://morrison-lab.github.io/lds/chapters/semi-supervised.html). Attention and transformers are in the [CSCI 481 notes](https://morrison-lab.github.io/dds/chapters/attention-overview.html).

# Project ideas

Any technique from the notes can be tried on a real data set. Each data set below has a copy on the [lecture notes site](https://morrison-lab.github.io/lds/) that you can download, and a prediction question to start from.

| Data | Source | Rows | Columns | Question to start from |
|:---|:---|:---|---:|---:|
| [Auto](https://morrison-lab.github.io/lds/chapters/data/auto.csv) | UCI Auto MPG ([Quinlan 1993](#ref-quinlan1993auto)), from the StatLib library; this copy is the one in the ISLP and ISLR2 packages ([James et al. 2023](#ref-james2023introduction)) | 392 | 9 | Predict a car’s fuel economy (`mpg`) from its engine and weight. |
| [Boston](https://morrison-lab.github.io/lds/chapters/data/boston.csv) | Harrison and Rubinfeld’s study of housing values in Boston suburbs ([Harrison and Rubinfeld 1978](#ref-harrison1978hedonic)); the copy in ISLP and ISLR2 ([James et al. 2023](#ref-james2023introduction)) | 506 | 13 | Predict a suburb’s median home value (`medv`) and ask which predictors matter. |
| [Carseats](https://morrison-lab.github.io/lds/chapters/data/carseats.csv) | A simulated data set of child car seat sales, from the ISLR2 package ([James et al. 2023](#ref-james2023introduction)) | 400 | 11 | Predict sales (`Sales`) at each store. |
| [Hitters](https://morrison-lab.github.io/lds/chapters/data/hitters.csv) | Major League Baseball statistics from the 1986 and 1987 seasons, from the ISLR2 package ([James et al. 2023](#ref-james2023introduction)) | 322 | 20 | Predict a player’s salary (`Salary`) from many correlated statistics. |
| [Smarket](https://morrison-lab.github.io/lds/chapters/data/smarket.csv) | Daily returns of the S&P 500 stock index, from the ISLR2 package ([James et al. 2023](#ref-james2023introduction)) | 1250 | 10 | Predict whether the market goes up or down (`Direction`) from the previous days’ returns. |
| [Spambase](https://morrison-lab.github.io/lds/chapters/data/spambase.csv) | UCI Spambase ([Hopkins et al. 1999](#ref-hopkins1999spambase)) | 4601 | 58 | Classify an email as spam or not from word and character frequencies (`Class`). |
| [WCGS](https://morrison-lab.github.io/lds/chapters/data/wcgs.csv) | The Western Collaborative Group Study of coronary heart disease ([Rosenman et al. 1975](#ref-rosenman1975coronary)) | 3154 | 5 | Predict coronary heart disease (`chd`) from age, body mass index, blood pressure and behavior pattern. |
| [Optdigits](https://morrison-lab.github.io/lds/chapters/data/optdigits-test.csv) | UCI Optical Recognition of Handwritten Digits ([Alpaydin and Kaynak 1998](#ref-alpaydin1998optdigits)); this file is its test set | 1797 | 65 | Classify a handwritten digit from an 8 by 8 grid of pixel counts. |

The `Auto` file has fewer rows than the UCI original, which also lists the cars with a missing horsepower; the ISLP copy drops them. The `Optdigits` file is the UCI test set, with the digit label in its last column.

To find data sets beyond these ones, search the official repositories of data sets:

- [Kaggle Datasets](https://www.kaggle.com/datasets) hosts data sets from many fields, with competitions on some.
- The [UCI Machine Learning Repository](https://archive.ics.uci.edu/) holds classic benchmark data sets, each with its own citation.
- [OpenML](https://www.openml.org/) lists data sets with standard train and test splits for comparing methods.
- [Hugging Face Datasets](https://huggingface.co/datasets) holds text, image and audio data sets.

For a larger project, try the [Vesuvius Challenge](https://scrollprize.org/get_started), an open prize competition to read papyrus scrolls that the eruption of Mount Vesuvius carbonized in 79 AD. One of its tasks is ink detection: labeling each pixel of a papyrus surface, extracted from a 3D X-ray scan of a scroll, as ink or not ink. The Challenge’s [ink-labels data set](https://scrollprize.org/data_datasets#ink-labels-2026-07) pairs scanned surfaces with ink masks, images that mark the ink pixels. A second mask marks the pixels whose labels are reliable, so compute the training loss and the test metrics only on those pixels. The Challenge’s [ink detection tutorial](https://scrollprize.org/tutorial5) trains a first model, and following it takes an NVIDIA GPU and about 25 GB of data for one scanned surface. Each scanned surface comes as a surface volume, a stack of X-ray slices sampled around the papyrus surface, and the model trains on small 3D patches of that volume. A patch may still include pixels with unreliable labels as input. Hold out a whole region of a surface for the test set, not random pixels, because neighboring pixels are strongly correlated, and keep the patches used for [training](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-training) from overlapping that region. The ink masks start as hand-drawn strokes. People then add the strokes that they can clearly see in an earlier model’s predictions, so an ink mask can still carry that model’s mistakes, in the [test set](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-test-set) as well as the [training set](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-training-set). So a high test score can partly mean that your model copies the earlier one. Read the [data license](https://dl.ash2txt.org/LICENSE.txt) before you start. Without the Challenge’s written consent, the license lets you share hidden text that you reveal, including ink images and related code, only on the Challenge’s Discord server, and it forbids redistributing the data.

Before you pick a data set, read where it came from, and cite it the way its page asks.

Back to top

## References

Alpaydin, E., and C. Kaynak. 1998. *Optical Recognition of Handwritten Digits*. UCI Machine Learning Repository. <https://doi.org/10.24432/C50P49>.

Harrison, David, and Daniel L. Rubinfeld. 1978. “Hedonic Housing Prices and the Demand for Clean Air.” *Journal of Environmental Economics and Management* 5 (1): 81–102. <https://doi.org/10.1016/0095-0696(78)90006-2>.

Hopkins, Mark, Erik Reeber, George Forman, and Jaap Suermondt. 1999. *Spambase*. UCI Machine Learning Repository. <https://doi.org/10.24432/C53G6X>.

James, Gareth, Daniela Witten, Trevor Hastie, Robert Tibshirani, and Jonathan Taylor. 2023. *An Introduction to Statistical Learning: With Applications in Python*. Springer. <https://doi.org/10.1007/978-3-031-38747-0>.

Quinlan, R. 1993. *Auto MPG*. UCI Machine Learning Repository. <https://doi.org/10.24432/C5859H>.

Rosenman, Ray H, Richard J Brand, C David Jenkins, Meyer Friedman, Reuben Straus, and Moses Wurm. 1975. “Coronary Heart Disease in the Western Collaborative Group Study: Final Follow-up Experience of 8 1/2 Years.” *JAMA* 233 (8): 872–77. <https://doi.org/10.1001/jama.1975.03260080034016>.
