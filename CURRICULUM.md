# Main curriculum

Python, machine learning, finance, data systems, cloud and AI agents. 81 weeks at 10 hours a week, or about 116 at 7. Each week: learn from the listed material, solve the problems, tick it off.

- **E / M / H** means easy, medium, hard. **Book** marks exercises from the book itself.
- **Needs math week N** means the topic is easier after that week of the [math curriculum](MATH.md). You can swap units around to fit.
- **LeetCode** problems follow the NeetCode 150 list. **Puzzles** come from Xinfeng Zhou's "Green Book", unless another source is named.
- In the cloud weeks (from week 23) set a budget alarm first, and delete what you created when you finish.


## Part 1: Foundations

### Week 1: Python core: types, control flow, functions, files

**Learn:** Python Crash Course 3e, ch2-8  
**Free option:** Official Python tutorial (docs.python.org/3/tutorial)  
**Tool:** Python built-ins (docs.python.org/3/tutorial §3-7)  

- [ ] (E) **FizzBuzz variants:** Classic FizzBuzz, then generalise to any list of (divisor, word) rules.
- [ ] (E) **Word frequency:** Read a text file, return the 10 most common words; first by hand with a dict, then with collections.Counter.
- [ ] (E) **Compound interest table:** Print a year-by-year table for principal P, rate r, n years, compounding m times per year.
- [ ] (M) **CSV price summary:** Read a CSV of date,close prices; return min, max, mean and the date of the biggest daily % move.
- [ ] (M) **Caesar and Vigenere cipher:** Encrypt/decrypt text with both ciphers; write a function that breaks Caesar by letter frequency.
- [ ] (M) **Mini bank ledger:** Process a list of deposit/withdraw/transfer commands across accounts; raise a custom error on overdraft.
- [ ] (E) **Book: Python Crash Course ch2-8 'Try it yourself':** Pick any 8 exercises across the chapters you found hardest.
- [ ] **LeetCode:** Contains Duplicate, Valid Anagram, Two Sum
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 2: Vectors, dot product, norms

**Needs math week 12**  
**Learn:** 3Blue1Brown Essence of Linear Algebra ep1-3; Mathematics for ML (MML) §2.1-2.4, §3.1-3.3  
**Free option:** MML book is free at mml-book.github.io  
**Tool:** NumPy arrays (NumPy 'Absolute beginners' guide (numpy.org/doc/stable/user/absolute_beginners.html))  

- [ ] (E) **Vector ops from scratch:** Implement add, scale, dot, norm using plain lists; verify against NumPy.
- [ ] (E) **Cosine similarity:** Write cosine_similarity(a, b) and find the most similar pair among 100 random vectors (vectorised).
- [ ] (M) **Projection:** Project vector b onto a; return the projection and the orthogonal residual; check they are perpendicular.
- [ ] (M) **Norm unit balls:** Plot the unit ball for L1, L2, L-inf norms in 2D with matplotlib.
- [ ] (M) **Portfolio as a vector:** Given weight vector w and return vector r, compute portfolio return w·r for 1,000 random portfolios at once (no loops).
- [ ] (E) **Book: MML ch2-3 exercises:** Do the end-of-chapter exercises on vectors and norms you can attempt.
- [ ] **LeetCode:** Group Anagrams, Top K Frequent Elements, Encode and Decode Strings
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 3: Classes, iterators, generators, testing with pytest

**Learn:** Python Crash Course 3e, ch9-11  
**Free option:** Real Python articles on OOP and generators  
**Tool:** pytest, dataclasses (pytest 'Get started' + Python docs on dataclasses)  

- [ ] (E) **Money class:** A Money dataclass with currency; support +, -, comparison; refuse to add different currencies.
- [ ] (M) **Order book entry classes:** Order(side, price, qty) and a tiny OrderBook that keeps best bid/ask; write 6 tests.
- [ ] (M) **Lazy price stream:** Generator that yields simulated prices forever (random walk); take the first N with itertools.islice.
- [ ] (M) **Moving average generator:** A generator that consumes a price stream and yields the running N-period moving average in O(1) per step.
- [ ] (M) **Custom iterator:** A DateRange class iterable over business days (skip weekends).
- [ ] (H) **LRU cache class:** Implement an LRU cache class with get/put in O(1) using dict + doubly linked list; test eviction.
- [ ] **LeetCode:** Product of Array Except Self, Valid Sudoku, Longest Consecutive Sequence
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 4: Matrices, linear maps, solving systems

**Needs math week 12**  
**Learn:** 3Blue1Brown Essence of LA ep3-7; MML ch2  
**Free option:** Gilbert Strang MIT 18.06 lectures 1-4  
**Tool:** numpy.linalg (NumPy linear algebra reference (numpy.linalg))  

- [ ] (E) **Matmul from scratch:** Implement matrix multiply with loops; compare speed with NumPy @ for 200x200.
- [ ] (M) **Gaussian elimination:** Implement Ax=b solver with partial pivoting; compare with np.linalg.solve.
- [ ] (M) **2D transforms:** Apply rotation, shear and scaling matrices to a square's corners and plot before/after.
- [ ] (M) **Rank and dependence:** Write a function that says whether a set of vectors is linearly independent using rank.
- [ ] (M) **Hedge ratio system:** Solve for asset weights that hit target exposures to 3 factors (3 equations, 3 unknowns).
- [ ] (E) **Book: MML ch2 exercises:** Attempt the exercises on matrices and linear systems.
- [ ] **LeetCode:** Valid Palindrome, Two Sum II - Input Array Is Sorted, 3Sum
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 5: Probability I: counting, conditioning, Bayes

**Needs math week 12**  
**Learn:** Blitzstein & Hwang, Intro to Probability, ch1-2; Stat110 lectures 1-6  
**Free option:** Book free at probabilitybook.net; lectures on YouTube  
**Tool:** random / numpy.random (numpy.random Generator docs)  

- [ ] (E) **Birthday problem:** Exact formula and a Monte Carlo check for n people.
- [ ] (M) **Monty Hall:** Simulate stick vs switch for 1e6 games (vectorised).
- [ ] (M) **Medical test Bayes:** Write posterior(prior, sensitivity, specificity); explore how base rates change it.
- [ ] (M) **Card probabilities:** P(flush), P(full house) in 5-card poker: count exactly with math.comb and simulate.
- [ ] (M) **Bayesian coin:** Update P(biased coin) after each flip in a sequence; plot the posterior over time.
- [ ] (E) **Book: Blitzstein ch1-2 exercises:** Do 8 of the end-of-chapter exercises.
- [ ] **LeetCode:** Container With Most Water, Trapping Rain Water, Best Time to Buy and Sell Stock
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 6: Derivatives, chain rule, gradients

**Needs math week 38**  
**Learn:** 3Blue1Brown Essence of Calculus ep1-4; MML §5.1-5.2  
**Free option:** Khan Academy Differential Calculus  
**Tool:** NumPy + matplotlib (matplotlib 'Quick start' guide)  

- [ ] (E) **Numerical derivative:** Finite-difference derivative; study error vs step size h on a log-log plot.
- [ ] (M) **Gradient checker:** Compare analytic gradient of f(x,y)=x²y+sin(y) with a numerical one.
- [ ] (M) **Newton's method:** Find roots of polynomials and sqrt(2) with Newton; count iterations to 1e-12.
- [ ] (M) **Implied volatility preview:** Use bisection then Newton to solve f(sigma)=target for a given monotone function.
- [ ] (M) **Plot a gradient field:** Plot the contour + gradient arrows of f(x,y)=x²+3y².
- [ ] (E) **Book: MML ch5 exercises (5.1-5.2):** Attempt the derivative exercises.
- [ ] **LeetCode:** Longest Substring Without Repeating Characters, Longest Repeating Character Replacement, Permutation in String
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 7: pandas and data wrangling

**Learn:** McKinney, Python for Data Analysis 3e, ch5-7, 10  
**Free option:** Book free at wesmckinney.com/book  
**Tool:** pandas (pandas '10 minutes to pandas')  

- [ ] (E) **Load and clean:** Download daily prices for 5 tickers with yfinance; handle missing days; save to Parquet.
- [ ] (M) **Daily returns table:** Compute daily and cumulative returns for each ticker without loops.
- [ ] (M) **Groupby stats:** Monthly mean return and volatility per ticker using groupby + resample.
- [ ] (M) **Merge datasets:** Join price data with a sector CSV; average return by sector.
- [ ] (M) **Pivot and melt:** Convert long (date, ticker, close) to wide and back.
- [ ] (H) **Data quality report:** Function that reports missing values, duplicates, outliers (>5 sd moves) per column.
- [ ] **LeetCode:** Minimum Window Substring, Sliding Window Maximum, Valid Parentheses
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 8: Probability II: random variables, expectation, distributions

**Needs math week 50**  
**Learn:** Blitzstein & Hwang ch3-5, 7  
**Free option:** Stat110 lectures 7-20  
**Tool:** scipy.stats (scipy.stats tutorial)  

- [ ] (E) **Expected dice games:** Expected value of max of two dice: exact and simulated.
- [ ] (M) **Coupon collector:** Expected draws to collect all n coupons; simulate and compare with n*H_n.
- [ ] (M) **Distribution fitter:** Fit normal and t distributions to daily returns; compare tails with a QQ plot.
- [ ] (M) **Covariance from scratch:** Compute covariance and correlation matrices manually, verify with np.cov.
- [ ] (M) **Poisson order arrivals:** Simulate order arrivals as a Poisson process; check inter-arrival times are exponential.
- [ ] (E) **Book: Blitzstein ch3-5 exercises:** Do 8 end-of-chapter exercises.
- [ ] **LeetCode:** Min Stack, Evaluate Reverse Polish Notation, Generate Parentheses
- [ ] **Puzzles:** 5 from Zhou ch2
- [ ] **Week complete**

### Week 9: Gradient descent and linear regression from scratch

**Needs math week 38**  
**Learn:** ISLP ch3; Karpathy 'The spelled-out intro to neural networks and backprop: building micrograd'  
**Free option:** ISLP free at statlearning.com  
**Tool:** NumPy vectorisation (NumPy broadcasting docs)  

- [ ] (E) **Normal equation:** Fit linear regression with the closed form; compare with sklearn.
- [ ] (M) **Batch gradient descent:** Fit the same model with GD; plot loss vs iteration for 3 learning rates.
- [ ] (M) **Stochastic and mini-batch GD:** Implement SGD and mini-batch; compare convergence.
- [ ] (M) **Beta of a stock:** Regress stock returns on market returns to estimate beta and alpha.
- [ ] (M) **Polynomial features:** Fit polynomials of degree 1-10; show overfitting on held-out data.
- [ ] (E) **Book: ISLP ch3 applied exercises:** Do 2-3 applied exercises in Python.
- [ ] **LeetCode:** Daily Temperatures, Car Fleet, Largest Rectangle in Histogram
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 10: Git, command line, virtual envs, Docker

**Learn:** MIT Missing Semester lectures 1 (shell), 2 (scripting), 6 (version control)  
**Free option:** missing.csail.mit.edu  
**Tool:** Docker (Docker 'Get started' guide (docs.docker.com/get-started))  

- [ ] (E) **Shell one-liners:** Count lines, find biggest files, grep for TODOs in a repo: write each as a one-liner and note it.
- [ ] (M) **Git branching exercise:** Create a repo, make conflicting branches, resolve a merge conflict, write the steps down.
- [ ] (M) **Dockerize a script:** Write a Dockerfile that runs your W7 data loader; pass ticker list as an env var.
- [ ] (M) **Docker compose with Postgres:** docker-compose with your app + a Postgres container; app writes rows to it.
- [ ] (M) **Makefile/task runner:** Add make (or a tasks.py) targets: test, lint, run, docker-build.
- [ ] **LeetCode:** Binary Search, Search a 2D Matrix, Koko Eating Bananas
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 11: Statistics: CLT, estimation, hypothesis tests

**Needs math week 50**  
**Learn:** Blitzstein & Hwang ch10; Bruce, Practical Statistics for Data Scientists, ch2-3  
**Free option:** OpenIntro Statistics (free) ch4-5  
**Tool:** scipy.stats, statsmodels (statsmodels 'Getting started')  

- [ ] (E) **CLT demo:** Show sample means of exponential draws become normal as n grows.
- [ ] (M) **Bootstrap CI:** Bootstrap a 95% confidence interval for a strategy's Sharpe ratio.
- [ ] (M) **t-test from scratch:** Implement a two-sample t-test; compare with scipy.
- [ ] (M) **Is this strategy luck?:** Generate 1,000 random strategies; count how many look 'significant' at p<0.05 (multiple testing).
- [ ] (M) **Regression inference:** Report coefficients, standard errors and p-values with statsmodels for the W9 beta regression.
- [ ] (E) **Book: Practical Statistics ch2-3 exercises:** Reproduce 2 of the chapter's examples in Python.
- [ ] **LeetCode:** Find Minimum in Rotated Sorted Array, Search in Rotated Sorted Array, Time Based Key-Value Store
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 12: Logistic regression, classification metrics, scikit-learn

**Needs math week 38**  
**Learn:** ISLP ch4  
**Free option:** Andrew Ng ML Specialization week 3 (audit free)  
**Tool:** scikit-learn (scikit-learn 'Getting started' + 'Model evaluation')  

- [ ] (M) **Logistic regression from scratch:** Implement with gradient descent; match sklearn coefficients.
- [ ] (M) **Metrics from scratch:** Implement confusion matrix, precision, recall, F1, ROC-AUC.
- [ ] (M) **Up/down classifier:** Predict next-day direction from lagged returns; report accuracy vs a naive baseline.
- [ ] (M) **Threshold tuning:** Choose a threshold that maximises a custom profit function.
- [ ] (M) **Imbalanced data:** Credit-default style dataset: compare class weights, resampling and threshold moving.
- [ ] (E) **Book: ISLP ch4 applied exercises:** Do 2 applied exercises.
- [ ] **LeetCode:** Median of Two Sorted Arrays, Reverse Linked List, Merge Two Sorted Lists
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 13: Capstone 1: stock direction predictor


- [ ] (M) **Data pipeline:** Download, clean and store 10 years of daily data for 20 tickers.
- [ ] (M) **Features:** Lagged returns, rolling volatility, momentum: built with pandas, no loops.
- [ ] (H) **Model from scratch:** Train your own logistic regression; compare with sklearn and a naive baseline.
- [ ] (M) **Honest evaluation:** Time-ordered train/test split; report metrics and a simple equity curve.
- [ ] (M) **Dockerize:** Run the full pipeline with one `docker run` command.
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** Reorder List, Remove Nth Node From End of List, Copy List with Random Pointer
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 14: Markets, instruments, returns, volatility

**Needs math week 18**  
**Learn:** Hilpisch, Python for Finance 2e, ch8; Harris, Trading and Exchanges, ch1-3  
**Free option:** Investopedia articles on equities, bonds, futures, options  
**Tool:** pandas + yfinance (yfinance README)  

- [ ] (E) **Simple vs log returns:** Show log returns add over time and simple returns add across assets.
- [ ] (M) **Annualised stats:** Annualised return, volatility, Sharpe, max drawdown for any price series.
- [ ] (M) **Rolling volatility:** Plot 21/63/252-day rolling volatility; find the highest-vol periods.
- [ ] (M) **Bond price and yield:** Price a fixed-coupon bond from yield and solve yield from price.
- [ ] (M) **Futures roll:** Given two futures contract series, build a continuous back-adjusted series.
- [ ] **LeetCode:** Add Two Numbers, Linked List Cycle, Find the Duplicate Number
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 15: SQL and PostgreSQL: joins, window functions, indexes

**Learn:** SQLBolt lessons 1-18; Mode SQL tutorial (window functions); Use the Index, Luke ch1-2  
**Free option:** All three are free online  
**Tool:** PostgreSQL + psycopg / SQLAlchemy (SQLAlchemy 2.0 tutorial (core part))  

- [ ] (E) **Schema design:** Design tables for tickers, daily prices and trades; write the DDL.
- [ ] (M) **Load prices:** Bulk-load W7 data into Postgres (COPY) from Python.
- [ ] (M) **Window functions:** Daily return, 20-day moving average and rank of returns per day, all in SQL.
- [ ] (M) **Top-N per group:** Best 3 days per ticker per year using ROW_NUMBER.
- [ ] (M) **Index tuning:** Time a query before/after adding an index; read EXPLAIN ANALYZE.
- [ ] (M) **SQL set:** Solve 5 LeetCode SQL 50 problems (any).
- [ ] **LeetCode:** LRU Cache, Merge k Sorted Lists, Reverse Nodes in k-Group
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 16: Bias/variance, regularization, cross-validation

**Needs math week 50**  
**Learn:** ISLP ch5-6  
**Free option:** StatQuest videos on bias/variance, ridge, lasso  
**Tool:** scikit-learn model_selection (scikit-learn 'Cross-validation' user guide)  

- [ ] (M) **Bias-variance simulation:** Simulate the decomposition for polynomial fits.
- [ ] (M) **Ridge from scratch:** Closed-form ridge; plot coefficient paths vs lambda.
- [ ] (M) **Lasso feature selection:** Use lasso to pick predictors out of 50 noisy features.
- [ ] (M) **Time-series CV:** Implement walk-forward split; compare with shuffled k-fold on returns (leakage).
- [ ] (M) **Hyperparameter search:** GridSearchCV with a Pipeline (scaler + model).
- [ ] (E) **Book: ISLP ch5-6 applied exercises:** Do 2 applied exercises.
- [ ] **LeetCode:** Invert Binary Tree, Maximum Depth of Binary Tree, Diameter of Binary Tree
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 17: Eigenvalues, SVD, PCA

**Needs math week 75**  
**Learn:** 3Blue1Brown Essence of LA ep13-14; MML ch4 and ch10  
**Free option:** Strang 18.06 lectures on eigenvalues and SVD  
**Tool:** NumPy deep dive: broadcasting, ufuncs (Rougier, From Python to NumPy, ch2-3 (free))  

- [ ] (M) **Power iteration:** Find the top eigenvector by power iteration; compare with np.linalg.eig.
- [ ] (M) **Image compression:** Compress a grayscale image with truncated SVD; plot error vs rank.
- [ ] (M) **PCA from scratch:** Implement PCA via SVD; match sklearn.
- [ ] (M) **Statistical factors:** PCA on 50 stocks' returns; interpret PC1 as the market factor.
- [ ] (H) **Source dive: broadcasting:** Read NumPy broadcasting docs and write 5 tricky broadcasting puzzles with answers.
- [ ] (E) **Book: MML ch4 exercises:** Attempt the matrix decomposition exercises.
- [ ] **LeetCode:** Balanced Binary Tree, Same Tree, Subtree of Another Tree
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 18: Trees, random forests, gradient boosting

**Needs math week 50**  
**Learn:** ISLP ch8  
**Free option:** StatQuest videos on decision trees, random forest, gradient boost  
**Tool:** scikit-learn + XGBoost (XGBoost 'Get started' + parameter docs)  

- [ ] (M) **Decision tree from scratch:** Implement a regression tree with max depth; compare with sklearn.
- [ ] (M) **Random forest from scratch:** Bag your trees with feature subsampling.
- [ ] (M) **Gradient boosting from scratch:** Simple boosting with squared loss using your tree.
- [ ] (M) **XGBoost on returns features:** Predict next-week returns; walk-forward CV; compare with ridge.
- [ ] (M) **Importance comparison:** Compare impurity importance vs permutation importance; explain disagreement.
- [ ] **LeetCode:** Lowest Common Ancestor of a Binary Search Tree, Binary Tree Level Order Traversal, Binary Tree Right Side View
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 19: Portfolio theory, CAPM, factor models, Sharpe

**Needs math week 75**  
**Learn:** Bodie, Kane, Marcus, Investments, ch6-7, 9-10  
**Free option:** Coursera 'Investment Management with Python and ML' (audit free)  
**Tool:** pandas + scipy.optimize (scipy.optimize.minimize docs)  

- [ ] (M) **Efficient frontier:** Plot the frontier for 10 assets; mark min-variance and max-Sharpe portfolios.
- [ ] (M) **Closed-form min variance:** Derive and implement w = Σ⁻¹1 / 1ᵀΣ⁻¹1.
- [ ] (M) **Fama-French regression:** Regress a stock on FF3 factors (Ken French data library).
- [ ] (M) **Rebalancing backtest:** Monthly rebalanced max-Sharpe portfolio vs equal weight.
- [ ] (M) **Covariance shrinkage:** Compare sample covariance vs Ledoit-Wolf for out-of-sample risk.
- [ ] **LeetCode:** Count Good Nodes in Binary Tree, Validate Binary Search Tree, Kth Smallest Element in a BST
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **Week complete**

### Week 20: DDIA Part I: data models, storage engines, encoding

**Learn:** Kleppmann, Designing Data-Intensive Applications, ch1-4  
**Free option:** Martin Kleppmann's distributed systems lecture series (YouTube)  
**Tool:** Python file I/O, struct (Python docs: struct, os, mmap)  

- [ ] (M) **Append-only KV store:** Bitcask-style store: append log + in-memory hash index; get/put/delete.
- [ ] (M) **Compaction:** Add segment files and background compaction/merge.
- [ ] (H) **SSTable + memtable:** Sorted memtable flushed to SSTable files; range scans.
- [ ] (M) **Crash recovery:** Rebuild the index from the log after a simulated crash; add checksums.
- [ ] (M) **Encoding benchmark:** Compare JSON vs pickle vs Protobuf/MessagePack size and speed for price ticks.
- [ ] **LeetCode:** Construct Binary Tree from Preorder and Inorder Traversal, Binary Tree Maximum Path Sum, Serialize and Deserialize Binary Tree
- [ ] **Puzzles:** 5 from Zhou ch4, first half
- [ ] **System design:** Alex Xu Vol 1 ch1 Scale from zero to millions of users
- [ ] **Week complete**

### Week 21: Time series: stationarity, ACF, AR/ARIMA, volatility clustering

**Needs math week 75**  
**Learn:** Hyndman & Athanasopoulos, Forecasting: Principles and Practice 3e, ch2, 3, 9  
**Free option:** Book free at otexts.com/fpp3  
**Tool:** pandas time series + statsmodels.tsa (pandas 'Time series / date functionality' guide)  

- [ ] (M) **ADF test:** Test prices vs returns for stationarity.
- [ ] (M) **ACF from scratch:** Implement autocorrelation; compare with statsmodels.
- [ ] (M) **AR(1) fit:** Fit AR(1) by least squares and by statsmodels; simulate from the fit.
- [ ] (M) **Volatility clustering:** Show squared returns are autocorrelated; fit a GARCH(1,1) with the `arch` package.
- [ ] (H) **Source dive: rolling windows:** Read how pandas implements rolling(); implement an O(n) rolling mean and std yourself.
- [ ] **LeetCode:** Implement Trie (Prefix Tree), Design Add and Search Words Data Structure, Word Search II
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **Week complete**

### Week 22: Neural nets from scratch to PyTorch

**Needs math week 50**  
**Learn:** Karpathy Neural Networks: Zero to Hero ep1-2 (micrograd, makemore part 1)  
**Free option:** All free on YouTube / pytorch.org  
**Tool:** PyTorch (pytorch.org 'Learn the Basics' tutorial)  

- [ ] (H) **micrograd:** Rebuild micrograd (Value class with backward()); train a tiny MLP.
- [ ] (M) **MLP in NumPy:** 2-layer net with manual backprop on a toy dataset; use your W6 grad_check.
- [ ] (M) **PyTorch port:** Rewrite the MLP in PyTorch; compare gradients with your NumPy version.
- [ ] (M) **Bigram model:** Character bigram language model (counts, then a neural version).
- [ ] (M) **Return classifier MLP:** MLP on your Capstone 1 features; compare with logistic regression.
- [ ] **LeetCode:** Kth Largest Element in a Stream, Last Stone Weight, K Closest Points to Origin
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **System design:** Alex Xu Vol 1 ch2 Back-of-the-envelope estimation
- [ ] **Week complete**

### Week 23: AWS core: IAM, VPC basics, EC2, S3, RDS, budgets

**Learn:** AWS Skill Builder: Cloud Practitioner Essentials (modules 1-6)  
**Free option:** AWS free tier + freeCodeCamp AWS Cloud Practitioner course  
**Tool:** boto3 + AWS CLI (boto3 'Quickstart' + AWS CLI getting started)  

- [ ] (E) **Budget alarm:** Create a $20/month budget with email alert (do this FIRST).
- [ ] (M) **IAM least privilege:** Create a role that can only read/write one S3 bucket; test that other buckets are denied.
- [ ] (M) **S3 with boto3:** Upload/download your Parquet files; list with prefix; set a lifecycle rule.
- [ ] (M) **EC2 job:** Launch an EC2 instance, run your Docker image, tear down.
- [ ] (M) **RDS Postgres:** Create a small RDS Postgres; load your W15 schema; connect securely.
- [ ] **LeetCode:** Kth Largest Element in an Array, Task Scheduler, Design Twitter
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **Week complete**

### Week 24: LLM APIs, prompting, structured output, first tool use

**Learn:** Anthropic Claude API docs (getting started, prompt engineering, tool use); Anthropic 'Building Effective Agents' blog post  
**Free option:** Anthropic courses on GitHub (anthropics/courses)  
**Tool:** anthropic Python SDK (Claude API docs: Messages API, tool use overview)  

- [ ] (E) **Hello Claude:** Call the API, stream a response, count tokens and cost.
- [ ] (M) **Earnings summariser:** Summarise an earnings press release into a fixed JSON schema; validate with pydantic.
- [ ] (M) **Tool use: price lookup:** Give the model a get_price(ticker, date) tool backed by your data.
- [ ] (M) **Prompt evaluation:** Write 20 test cases and score two prompt variants automatically.
- [ ] (M) **Classification at scale:** Classify 200 headlines into sentiment classes with batching and retries.
- [ ] **LeetCode:** Find Median from Data Stream, Subsets, Combination Sum
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **System design:** Alex Xu Vol 1 ch3 A framework for system design
- [ ] **Week complete**

### Week 25: Backtesting basics: lookahead, survivorship, costs

**Needs math week 18**  
**Learn:** Ernest Chan, Quantitative Trading, ch3; Lopez de Prado, Advances in Financial ML, ch7 (intro)  
**Free option:** QuantStart articles on backtesting biases  
**Tool:** pandas (vectorised backtests) (pandas shift/rolling docs)  

- [ ] (M) **Vectorised backtester:** Signals -> positions (shifted!) -> PnL with costs.
- [ ] (M) **Lookahead bug hunt:** Introduce a lookahead bug on purpose; show how good it looks; fix it.
- [ ] (M) **Cost sensitivity:** Plot Sharpe vs cost per trade for a momentum strategy.
- [ ] (M) **Event-driven backtester:** Simple event loop with orders and fills; compare with the vectorised result.
- [ ] (M) **Tear sheet:** Generate a one-page report: equity curve, drawdown, monthly returns heatmap.
- [ ] **LeetCode:** Permutations, Subsets II, Combination Sum II
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **Week complete**

### Week 26: Capstone 2: signal research pipeline on AWS


- [ ] (M) **Data in RDS:** Daily prices for ~100 stocks in Postgres on RDS.
- [ ] (M) **Feature store table:** Compute features in SQL/pandas and store them.
- [ ] (H) **Walk-forward XGBoost:** Weekly cross-sectional ranking model; walk-forward retraining.
- [ ] (M) **Honest backtest:** Long-short top/bottom decile with costs; tear sheet.
- [ ] (M) **Research report:** 2-page write-up: hypothesis, method, results, what could be wrong.
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** Word Search, Palindrome Partitioning, Letter Combinations of a Phone Number
- [ ] **Puzzles:** 5 from Zhou ch4, second half, and ch3
- [ ] **System design:** Alex Xu Vol 1 ch4 Design a rate limiter
- [ ] **Week complete**


## Part 2: Depth

### Week 27: Multivariable and matrix calculus

**Needs math week 87**  
**Learn:** MML §5.3-5.6; Parr & Howard, 'The Matrix Calculus You Need for Deep Learning' (free paper)  
**Free option:** Both free online  
**Tool:** NumPy + torch.autograd for checking (PyTorch autograd tutorial)  

- [ ] (M) **Jacobian checker:** Numerically compute Jacobians and compare with torch.autograd.functional.jacobian.
- [ ] (M) **Gradient of least squares:** Derive ∇‖Xw−y‖² by hand; verify numerically.
- [ ] (M) **Softmax Jacobian:** Derive and implement the softmax Jacobian; verify.
- [ ] (M) **Hessian and curvature:** Compute the Hessian of a 2D function; relate eigenvalues to the shape of the bowl.
- [ ] (M) **Taylor approximation:** Second-order Taylor approx of a bond price in yield (duration + convexity).
- [ ] **LeetCode:** N-Queens, Number of Islands, Clone Graph
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **Week complete**

### Week 28: Backprop in depth, initialization, BatchNorm, optimizers

**Needs math week 87**  
**Learn:** Karpathy Zero to Hero ep3-5 (makemore MLP, activations & BatchNorm, backprop ninja); d2l.ai ch12 (optimization algorithms)  
**Free option:** d2l.ai is free  
**Tool:** PyTorch internals (source dive) (PyTorch docs: torch.autograd mechanics; nn.Module source)  

- [ ] (H) **Backprop ninja:** Manually backprop through the makemore MLP including BatchNorm; match autograd.
- [ ] (M) **Optimizers from scratch:** Implement SGD, momentum, Adam; race them on the Rosenbrock function.
- [ ] (M) **Init experiments:** Show vanishing/exploding activations with bad init; fix with Kaiming.
- [ ] (M) **LayerNorm from scratch:** Implement LayerNorm forward/backward; test against nn.LayerNorm.
- [ ] (H) **Source dive: nn.Module:** Read nn.Module's __call__, parameters() and register_buffer; write a mini-Module class.
- [ ] **LeetCode:** Max Area of Island, Pacific Atlantic Water Flow, Surrounded Regions
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch5 Design consistent hashing
- [ ] **Week complete**

### Week 29: Infrastructure as code and CI/CD: Terraform, GitHub Actions

**Learn:** HashiCorp Terraform AWS tutorials; GitHub Actions documentation: workflows, secrets  
**Free option:** Both free  
**Tool:** Terraform + GitHub Actions (Terraform 'Get started - AWS' tutorial; GitHub Actions quickstart)  

- [ ] (M) **S3 + IAM in Terraform:** Recreate your W23 bucket and role in Terraform.
- [ ] (M) **RDS in Terraform:** RDS Postgres + security group as a module with variables.
- [ ] (M) **CI pipeline:** GitHub Actions: ruff + pytest on push for your signal-research repo.
- [ ] (M) **Remote state:** Store state in S3 with locking.
- [ ] (M) **Teardown script:** One command destroys everything; verify the bill is zero next day.
- [ ] **LeetCode:** Rotting Oranges, Walls and Gates, Course Schedule
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **Week complete**

### Week 30: CNNs and training engineering in PyTorch

**Learn:** d2l.ai ch7-8  
**Free option:** Stanford CS231n notes (free)  
**Tool:** PyTorch DataLoader, torchvision (PyTorch 'Datasets & DataLoaders' + 'Optimizing model parameters')  

- [ ] (M) **Conv2d from scratch:** Implement a 2D convolution with NumPy; match nn.Conv2d.
- [ ] (M) **CIFAR-10 CNN:** Train a small CNN to >75% accuracy.
- [ ] (M) **ResNet block:** Implement a residual block; show deeper nets train better with skips.
- [ ] (M) **Training utilities:** Write a reusable trainer: LR scheduler, checkpointing, early stopping, logging.
- [ ] (M) **1D CNN on returns:** Apply a 1D CNN to rolling return windows; compare to the MLP.
- [ ] **LeetCode:** Course Schedule II, Redundant Connection, Number of Connected Components in an Undirected Graph
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch6 Design a key-value store
- [ ] **Week complete**

### Week 31: Embeddings, RNN/LSTM, language modeling

**Learn:** Karpathy makemore videos (parts 2-5); d2l.ai ch9-10  
**Free option:** Colah's blog 'Understanding LSTMs'  
**Tool:** PyTorch nn.Embedding, nn.LSTM (PyTorch docs: nn.Embedding, nn.LSTM)  

- [ ] (M) **Embedding visualisation:** Train char embeddings; plot them in 2D with PCA.
- [ ] (M) **RNN from scratch:** Character RNN with manual forward; use autograd for backward.
- [ ] (M) **LSTM language model:** Train an LSTM on a text corpus; sample text.
- [ ] (M) **Perplexity:** Compute perplexity on held-out text for bigram vs MLP vs LSTM.
- [ ] (M) **Sequence regression:** LSTM to predict next-day realised volatility from past returns.
- [ ] **LeetCode:** Graph Valid Tree, Word Ladder, Reconstruct Itinerary
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **ML design:** Design a news-sentiment trading signal pipeline
- [ ] **Week complete**

### Week 32: Information theory and maximum likelihood

**Needs math week 98**  
**Learn:** MML ch6 and ch8; Chris Olah, 'Visual Information Theory' (blog)  
**Free option:** David MacKay, Information Theory, Inference and Learning Algorithms (free) ch1-2  
**Tool:** NumPy + scipy (scipy.special docs (entr, kl_div))  

- [ ] (E) **Entropy of distributions:** Compute entropy of coin, die and English letter distributions.
- [ ] (M) **Cross-entropy = NLL:** Show numerically that minimising cross-entropy equals maximising likelihood.
- [ ] (M) **KL asymmetry:** Fit a single Gaussian to a bimodal distribution by forward vs reverse KL; plot both.
- [ ] (M) **MLE from scratch:** MLE of normal and Student-t parameters for returns using scipy.optimize.
- [ ] (M) **MAP = ridge:** Show a Gaussian prior on weights gives ridge regression.
- [ ] **LeetCode:** Min Cost to Connect All Points, Network Delay Time, Swim in Rising Water
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch7 Design a unique ID generator
- [ ] **Week complete**

### Week 33: Attention and the Transformer: build a GPT from scratch

**Learn:** Vaswani et al. 2017, 'Attention Is All You Need'; Karpathy 'Let's build GPT: from scratch, in code, spelled out'; Jay Alammar, 'The Illustrated Transformer'; Your repo: ai_architectures/transformers  
**Free option:** All free online  
**Tool:** PyTorch (PyTorch nn.MultiheadAttention docs)  

- [ ] (M) **Attention from scratch:** Implement scaled dot-product attention with masking; test against PyTorch.
- [ ] (M) **Multi-head attention:** Implement MHA with reshapes only (no loops over heads).
- [ ] (H) **Mini GPT:** Build a character-level GPT and train on Tiny Shakespeare.
- [ ] (M) **Attention visualisation:** Plot attention maps for a trained model.
- [ ] (M) **Ablations:** Remove positional encoding / residuals / LayerNorm one at a time; record loss.
- [ ] **LeetCode:** Alien Dictionary, Cheapest Flights Within K Stops, Climbing Stairs
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **Week complete**

### Week 34: DDIA: replication and partitioning

**Learn:** DDIA ch5-6  
**Free option:** Kleppmann's 'Distributed Systems' lecture notes (Cambridge, free)  
**Tool:** asyncio (Python docs: asyncio high-level API)  

- [ ] (M) **Leader-follower simulator:** Simulate async replication with lag; show read-your-writes violations.
- [ ] (M) **Quorum reads/writes:** Leaderless store with N, R, W; show when stale reads happen.
- [ ] (M) **Consistent hashing:** Implement a hash ring with virtual nodes; measure key movement when a node is added.
- [ ] (M) **Partitioned tinykv:** Partition your W20 KV store across 3 processes with a router.
- [ ] (M) **Design a KV store:** Write a 1-page design (Xu vol1 ch6) and compare with your code.
- [ ] **LeetCode:** Min Cost Climbing Stairs, House Robber, House Robber II
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch8 Design a URL shortener
- [ ] **Week complete**

### Week 35: Transformer architectures: BERT, GPT, T5, ViT; BPE tokenization

**Learn:** Karpathy 'Let's build the GPT Tokenizer'; Raschka, Build a Large Language Model (From Scratch), ch2-4; BERT paper (Devlin et al. 2018); ViT paper (Dosovitskiy et al. 2020)  
**Free option:** HF course free; papers on arXiv  
**Tool:** Hugging Face transformers + tokenizers (Hugging Face LLM course ch1-2)  

- [ ] (M) **BPE tokenizer:** Implement byte-pair encoding training and encode/decode; compare with tiktoken.
- [ ] (M) **Encoder vs decoder masks:** Show the mask difference in your W33 code; convert your GPT into a BERT-style encoder.
- [ ] (M) **Masked LM training:** Train a tiny BERT-style model with masked-token objective.
- [ ] (M) **Fine-tune a pretrained BERT:** Fine-tune a small pretrained model (e.g. DistilBERT) for financial headline sentiment.
- [ ] (M) **Tiny ViT:** Patch-embedding + transformer encoder on MNIST/CIFAR.
- [ ] (M) **Architecture comparison table:** One page: objective, masking, typical use, famous models for each family.
- [ ] **LeetCode:** Longest Palindromic Substring, Palindromic Substrings, Decode Ways
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **ML design:** Design a feature store for daily equity models
- [ ] **Week complete**

### Week 36: Cloud data platform: S3 data lake, Parquet/Arrow, Athena/Glue, DuckDB

**Learn:** AWS docs: Athena getting started, Glue Data Catalog; Apache Parquet / Arrow overview docs  
**Free option:** DuckDB runs locally for free  
**Tool:** PyArrow + DuckDB (DuckDB Python API docs; PyArrow datasets docs)  

- [ ] (M) **Partitioned lake:** Write prices to S3 as Parquet partitioned by year/month/ticker.
- [ ] (M) **DuckDB on Parquet:** Query the lake locally with DuckDB; compare speed vs pandas.
- [ ] (M) **Athena table:** Create a Glue table and run the same queries in Athena; note cost per query.
- [ ] (M) **Format benchmark:** CSV vs Parquet (snappy/zstd) size and read speed.
- [ ] (M) **Terraform the lake:** Bucket, Glue database and Athena workgroup in Terraform.
- [ ] **LeetCode:** Coin Change, Maximum Product Subarray, Word Break
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch9 Design a web crawler
- [ ] **Week complete**

### Week 37: Markov chains, random walks, martingale intuition

**Needs math week 98**  
**Learn:** Blitzstein & Hwang ch11; Zhou (the "Green Book"), ch5 (first half)  
**Free option:** Stat110 Markov chain lectures  
**Tool:** NumPy simulation (numpy.random.Generator.choice docs)  

- [ ] (M) **Stationary distribution:** Find it by eigenvectors and by simulation.
- [ ] (M) **Gambler's ruin:** Exact probability of ruin and simulation; expected duration.
- [ ] (M) **Regime model:** 2-state bull/bear Markov chain fitted to returns; simulate paths.
- [ ] (M) **Expected hitting times:** Expected flips until HH vs HT: exact (linear equations) and simulated.
- [ ] (M) **Random walk properties:** Simulate a symmetric random walk; verify E[S_n]=0 and Var=n; first return times.
- [ ] **LeetCode:** Longest Increasing Subsequence, Partition Equal Subset Sum, Unique Paths
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **Week complete**

### Week 38: DDIA: transactions, faults, consistency and consensus; Raft

**Learn:** DDIA ch7-9; Ongaro & Ousterhout, 'In Search of an Understandable Consensus Algorithm' (Raft paper); MIT 6.5840 lectures on Raft  
**Free option:** raft.github.io visualisation  
**Tool:** asyncio networking (asyncio streams docs)  

- [ ] (M) **Isolation anomalies:** Reproduce lost update and write skew in Postgres with two sessions; fix with SERIALIZABLE.
- [ ] (M) **Lamport and vector clocks:** Implement both; order events from 3 simulated nodes.
- [ ] (H) **Raft leader election:** Raft election with asyncio nodes, randomized timeouts, heartbeats; kill the leader and re-elect.
- [ ] (H) **Raft log replication:** Add log replication and commit index (stretch).
- [ ] (M) **Linearizability checker:** Brute-force checker for small histories of a register.
- [ ] **LeetCode:** Longest Common Subsequence, Best Time to Buy and Sell Stock with Cooldown, Coin Change II
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch10 Design a notification system
- [ ] **Week complete**

### Week 39: MDPs, Bellman equations, value and policy iteration

**Needs math week 98**  
**Learn:** Sutton & Barto, Reinforcement Learning 2e, ch3-4; David Silver RL lectures 1-3  
**Free option:** Book free at incompleteideas.net/book  
**Tool:** NumPy (Gymnasium 'Basic usage' docs)  

- [ ] (M) **Gridworld MDP:** Build a gridworld with rewards and walls.
- [ ] (M) **Policy evaluation:** Iterative policy evaluation for a random policy.
- [ ] (M) **Value iteration:** Solve the gridworld; visualise the optimal policy.
- [ ] (M) **Policy iteration:** Implement and compare iterations needed vs value iteration.
- [ ] (M) **Optimal stopping MDP:** Model 'sell an asset with random offers' as an MDP; solve for the threshold policy.
- [ ] (E) **Book: Sutton & Barto ch3-4 exercises:** Pen-and-paper exercises.
- [ ] **LeetCode:** Target Sum, Interleaving String, Longest Increasing Path in a Matrix
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **ML design:** Design an ML model monitoring system (drift, decay)
- [ ] **Week complete**

### Week 40: Capstone 3: small GPT on financial text

**Free option:** Google Colab free GPU as fallback  

- [ ] (M) **Corpus:** Collect financial text (SEC filings, news headlines, earnings call transcripts with a permissive source).
- [ ] (M) **Tokenizer:** Train your BPE tokenizer on it.
- [ ] (H) **Train GPT:** Train your GPT on a cloud GPU (spot instance, budget alarm on).
- [ ] (M) **Ablations:** Depth, width, context length vs validation loss table.
- [ ] (M) **Embedding probe:** Use the model's embeddings for headline sentiment; compare to fine-tuned BERT.
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** Distinct Subsequences, Edit Distance, Burst Balloons
- [ ] **Puzzles:** 5 from Zhou ch5
- [ ] **System design:** Alex Xu Vol 1 ch11 Design a news feed system
- [ ] **Week complete**

### Week 41: Monte Carlo, TD learning, Q-learning, SARSA

**Learn:** Sutton & Barto ch5-6  
**Free option:** David Silver lectures 4-5  
**Tool:** Gymnasium (Gymnasium environment creation tutorial)  

- [ ] (M) **Blackjack MC:** Monte Carlo control on Gymnasium Blackjack; plot the policy.
- [ ] (M) **TD(0) prediction:** Random walk example from the book; compare TD vs MC error.
- [ ] (M) **Cliff walking:** SARSA vs Q-learning on CliffWalking; explain the path difference.
- [ ] (M) **Custom env:** Write a Gymnasium env: trading one asset with a mean-reverting price.
- [ ] (M) **Q-learning trader:** Tabular Q-learning on your env with discretised state.
- [ ] **LeetCode:** Regular Expression Matching, Maximum Subarray, Jump Game
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **Week complete**

### Week 42: Options, Black-Scholes, Greeks, volatility surface

**Needs math week 98**  
**Learn:** Hull, Options, Futures and Other Derivatives, ch10-11, 15, 19-20  
**Free option:** MIT OCW 18.S096 'Topics in Mathematics with Applications in Finance' lectures  
**Tool:** NumPy + scipy (vectorised pricing) (scipy.stats.norm docs)  

- [ ] (M) **Binomial tree pricer:** European and American options; converge to Black-Scholes.
- [ ] (M) **Black-Scholes + Greeks:** Vectorised pricer and Greeks; check Greeks by finite differences.
- [ ] (M) **Implied vol solver:** Newton + bisection fallback; build a smile from option quotes.
- [ ] (M) **Delta hedging simulation:** Hedge a short call daily on simulated GBM paths; PnL distribution.
- [ ] (M) **Put-call parity checker:** Find parity violations in a quote snapshot.
- [ ] **LeetCode:** Jump Game II, Gas Station, Hand of Straights
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 1 ch12 Design a chat system
- [ ] **Week complete**

### Week 43: DDIA: batch and stream processing; Kafka, Spark

**Learn:** DDIA ch10-11; AWS Kinesis / MSK overview docs  
**Free option:** Kafka runs locally in Docker  
**Tool:** confluent-kafka / PySpark (Kafka quickstart; PySpark DataFrame quickstart)  

- [ ] (M) **MapReduce word count:** Implement map/shuffle/reduce in pure Python with multiprocessing.
- [ ] (M) **Kafka tick pipeline:** Producer streams simulated ticks; consumer builds 1-minute OHLC bars.
- [ ] (M) **Windowing:** Tumbling vs sliding windows with late data handling.
- [ ] (M) **Spark batch job:** PySpark job computing daily features over the data lake.
- [ ] (M) **Idempotent consumer:** Make the consumer safe to replay (dedupe by offset/key).
- [ ] **LeetCode:** Merge Triplets to Form Target Triplet, Partition Labels, Valid Parenthesis String
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **ML design:** Design an LLM-based research assistant with RAG
- [ ] **Week complete**

### Week 44: Deep RL: DQN, REINFORCE, actor-critic

**Learn:** Sutton & Barto ch13; OpenAI Spinning Up docs  
**Free option:** Hugging Face Deep RL course units 3-4  
**Tool:** PyTorch + Gymnasium (OpenAI Spinning Up 'Intro to RL' parts 1-3)  

- [ ] (M) **DQN on CartPole:** Replay buffer + target network; solve CartPole.
- [ ] (M) **REINFORCE:** Vanilla policy gradient on CartPole; add a baseline.
- [ ] (M) **Actor-critic (A2C):** Implement and compare sample efficiency.
- [ ] (M) **DQN trader:** Replace your W41 tabular agent with DQN on continuous features.
- [ ] (M) **Reward shaping study:** Show how different reward definitions change the trading agent's behaviour.
- [ ] **LeetCode:** Insert Interval, Merge Intervals, Non-overlapping Intervals
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 1 ch13 Design a search autocomplete system
- [ ] **Week complete**

### Week 45: RAG: chunking, embeddings, vector search, retrieval evals

**Learn:** Anthropic 'Introducing Contextual Retrieval' blog post; pgvector docs  
**Free option:** sentence-transformers for free local embeddings  
**Tool:** pgvector + embeddings API (pgvector README)  

- [ ] (M) **Chunker:** Chunk 10-K filings by section and by tokens; compare.
- [ ] (M) **Vector store:** Store embeddings in Postgres + pgvector; k-NN queries.
- [ ] (M) **Hybrid search:** Combine BM25 and vector scores; evaluate recall@k.
- [ ] (M) **Eval set:** Write 50 question/answer pairs over filings; measure retrieval recall and answer accuracy.
- [ ] (M) **Contextual retrieval:** Add chunk context before embedding; measure the improvement.
- [ ] **LeetCode:** Meeting Rooms, Meeting Rooms II, Minimum Interval to Include Each Query
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **Week complete**

### Week 46: Serverless and event-driven: Lambda, SQS/SNS, EventBridge, Step Functions

**Learn:** AWS Lambda developer guide; AWS Step Functions developer guide  
**Free option:** Mostly within AWS free tier  
**Tool:** boto3 + AWS SAM or Terraform (AWS Lambda Python developer guide)  

- [ ] (M) **Lambda ingest:** Lambda that downloads yesterday's prices and writes to the S3 lake.
- [ ] (M) **Schedule:** EventBridge cron to run it every weekday after market close.
- [ ] (M) **Queue fan-out:** SQS fan-out: one message per ticker processed by Lambda workers.
- [ ] (M) **Step Functions workflow:** Ingest -> features -> model scoring -> SNS email.
- [ ] (M) **Failure handling:** Retries, dead-letter queue, alarm on failure.
- [ ] **LeetCode:** Rotate Image, Spiral Matrix, Set Matrix Zeroes
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 1 ch14 Design YouTube
- [ ] **Week complete**

### Week 47: Brownian motion, Ito intuition, GBM, Monte Carlo pricing

**Needs math week 98**  
**Learn:** Hull ch14 and ch21; Paul Wilmott Introduces Quantitative Finance, ch4-6  
**Free option:** MIT 18.S096 stochastic calculus lectures  
**Tool:** NumPy vectorised Monte Carlo (NumPy random Generator performance notes)  

- [ ] (M) **Brownian motion:** Simulate paths; check quadratic variation ≈ t.
- [ ] (M) **GBM:** Simulate GBM; verify terminal distribution is lognormal.
- [ ] (M) **MC option pricer:** Price European calls by MC; converge to Black-Scholes; plot error vs paths.
- [ ] (M) **Variance reduction:** Antithetic variates and control variates; measure variance reduction.
- [ ] (M) **Path-dependent options:** Price Asian and barrier options by MC.
- [ ] **LeetCode:** Happy Number, Plus One, Pow(x, n)
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **ML design:** Design a backtesting platform for 100 researchers
- [ ] **Week complete**

### Week 48: Agent loops, MCP servers, Claude Agent SDK

**Learn:** MCP specification and docs; Claude Agent SDK documentation; Anthropic 'Building Effective Agents'  
**Free option:** All free  
**Tool:** Claude Agent SDK + MCP Python SDK (Model Context Protocol docs (modelcontextprotocol.io))  

- [ ] (M) **Agent loop from scratch:** Write a raw tool-use loop with the Messages API (no framework).
- [ ] (M) **MCP server:** MCP server exposing your price DB and backtester as tools.
- [ ] (M) **Agent SDK agent:** Rebuild the agent with the Claude Agent SDK using your MCP server.
- [ ] (M) **Tool design study:** Compare a vague vs a well-described tool on 20 tasks.
- [ ] (M) **Long task:** Agent that researches a ticker across several tools and writes a report.
- [ ] **LeetCode:** Multiply Strings, Detect Squares, Single Number
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 1 ch15 Design Google Drive
- [ ] **Week complete**

### Week 49: Trading system design: market data, time-series databases, low latency

**Learn:** Alex Xu, System Design, Vol 2, 'Stock Exchange' chapter; TimescaleDB docs  
**Free option:** Jane Street / LMAX tech talks on YouTube (LMAX Disruptor)  
**Tool:** TimescaleDB / Postgres (TimescaleDB hypertables docs)  

- [ ] (H) **Matching engine:** Price-time priority limit order book with add/cancel/match; tests.
- [ ] (M) **Throughput benchmark:** Measure orders/sec; profile and optimise.
- [ ] (M) **Time-series DB:** Load ticks into TimescaleDB; continuous aggregates for bars.
- [ ] (M) **Design doc:** Design a market data system for 10M msgs/sec: diagrams + trade-offs.
- [ ] (M) **Replay system:** Replay a day of ticks deterministically from a log.
- [ ] **LeetCode:** Number of 1 Bits, Counting Bits, Reverse Bits
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **Week complete**

### Week 50: PPO, RLHF, DPO

**Learn:** OpenAI Spinning Up: PPO; Nathan Lambert, RLHF Book (rlhfbook.com); Rafailov et al. 2023, Direct Preference Optimization  
**Free option:** All free  
**Tool:** PyTorch + Hugging Face TRL (Hugging Face TRL docs (DPO trainer))  

- [ ] (H) **PPO from scratch:** PPO on CartPole/LunarLander; compare with your A2C.
- [ ] (M) **Reward model:** Train a reward model on a small preference dataset.
- [ ] (M) **DPO:** DPO-tune a tiny language model with TRL on preference pairs.
- [ ] (M) **KL penalty study:** Show what happens to outputs as the KL penalty shrinks (reward hacking).
- [ ] (M) **Explainer:** 1-page explanation of RLHF vs DPO.
- [ ] **LeetCode:** Missing Number, Sum of Two Integers, Reverse Integer
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 2: Proximity service
- [ ] **Week complete**

### Week 51: Stat-arb, pairs trading, cointegration, mean reversion

**Learn:** Ernest Chan, Algorithmic Trading, ch2-4  
**Free option:** QuantStart articles on cointegration  
**Tool:** statsmodels + pandas (statsmodels coint / OLS docs)  

- [ ] (M) **Pair search:** Scan a sector for cointegrated pairs; correct for multiple testing.
- [ ] (M) **Half-life:** Estimate mean-reversion half-life with an OU regression.
- [ ] (M) **Pairs backtest:** Z-score entry/exit with costs on your backtester.
- [ ] (M) **Kalman hedge ratio:** Dynamic hedge ratio with a Kalman filter; compare with static OLS.
- [ ] (M) **Out-of-sample decay:** Show how pairs break down out of sample.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **ML design:** Design a real-time fraud/anomaly detector
- [ ] **Week complete**

### Week 52: Agent evals, reliability, guardrails, multi-agent patterns

**Learn:** Anthropic docs on evaluations; Anthropic engineering posts on multi-agent research systems  
**Free option:** All free  
**Tool:** pytest-style eval harness (Anthropic docs: 'Define success criteria' and 'Create strong empirical evaluations')  

- [ ] (M) **Eval harness:** Run your W48 agent on 30 tasks with automatic graders; track pass rate.
- [ ] (M) **LLM judge calibration:** Compare LLM-judge scores with your own labels on 50 outputs.
- [ ] (M) **Guardrails:** Block unsafe tool calls (e.g. trades above a limit) with validation.
- [ ] (M) **Orchestrator-worker:** Orchestrator splits a research task to parallel workers; merge results.
- [ ] (M) **Regression tests:** Run the eval suite in CI on every prompt change.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 2: Nearby friends
- [ ] **Week complete**

### Week 53: Database internals: B-trees, LSM trees, query execution

**Learn:** Alex Petrov, Database Internals, ch1-7 (selected); CMU 15-445 lectures (Andy Pavlo) on storage, indexes, query execution  
**Free option:** CMU 15-445 lectures free on YouTube  
**Tool:** Python (build a tiny DB) (SQLite 'Architecture' doc page)  

- [ ] (H) **B+tree:** Implement insert/search/range-scan on a B+tree with page-sized nodes.
- [ ] (M) **Buffer pool:** LRU buffer pool over a file of fixed-size pages.
- [ ] (M) **Join algorithms:** Nested loop vs hash join vs sort-merge join; benchmark.
- [ ] (M) **Bloom filter:** Implement and add to your LSM store from W20.
- [ ] (M) **EXPLAIN study:** Read 5 Postgres EXPLAIN plans from your project; explain each choice.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **Week complete**

### Week 54: Capstone 4: market-research agent, serverless on AWS


- [ ] (M) **Ingestion:** Serverless ingestion of filings/news into S3 + pgvector.
- [ ] (M) **Agent:** Agent with RAG + price DB tools + backtest tool via MCP.
- [ ] (M) **Evals:** Eval suite with 50 tasks run in CI.
- [ ] (M) **Deploy:** Lambda/ECS deployment with Terraform; daily brief emailed via SNS.
- [ ] (M) **Cost report:** Track token and AWS cost per daily brief.
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from Zhou ch6-7, or Mosteller, Fifty Challenging Problems in Probability
- [ ] **System design:** Alex Xu Vol 2: Google Maps
- [ ] **Week complete**


## Part 3: Advanced

### Week 55: Modern LLM internals: RoPE, RMSNorm, SwiGLU, GQA, KV cache

**Learn:** Karpathy 'Let's reproduce GPT-2 (124M)'; Llama 2 and Llama 3 papers (architecture sections)  
**Free option:** Free online  
**Tool:** PyTorch (nanoGPT source dive) (nanoGPT repository README and model.py)  

- [ ] (M) **RoPE:** Implement rotary embeddings; verify relative-position property numerically.
- [ ] (M) **RMSNorm + SwiGLU:** Implement both; swap into your GPT; compare loss.
- [ ] (M) **GQA:** Grouped-query attention; measure KV memory saved.
- [ ] (M) **KV cache:** Add KV caching to generation; benchmark tokens/sec before/after.
- [ ] (H) **Llama-style model:** Upgrade your GPT to a Llama-style block and load small open weights if feasible.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **ML design:** Design a recommendation system (Huyen ch on case studies)
- [ ] **Week complete**

### Week 56: Efficient and scaled transformers: FlashAttention, MoE, long context, scaling laws

**Learn:** Dao et al., FlashAttention paper; Fedus et al., Switch Transformers; Mixtral paper; Hoffmann et al. 2022 (Chinchilla scaling laws)  
**Free option:** Papers on arXiv  
**Tool:** PyTorch scaled_dot_product_attention (PyTorch SDPA docs)  

- [ ] (M) **Tiled attention:** Implement blockwise/online-softmax attention in NumPy; match standard attention.
- [ ] (M) **SDPA benchmark:** Compare naive vs torch SDPA memory/speed across sequence lengths.
- [ ] (M) **MoE layer:** Top-k gated MoE MLP with load-balancing loss.
- [ ] (M) **Scaling-law fit:** Train 5 model sizes briefly; fit loss vs compute power law.
- [ ] (M) **Sliding-window attention:** Implement local attention masks; measure quality vs context.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Distributed message queue
- [ ] **Week complete**

### Week 57: LLM serving: batching, PagedAttention, quantization, GPU basics

**Learn:** Kwon et al., vLLM / PagedAttention paper; Horace He, 'Making Deep Learning Go Brrrr From First Principles' (blog)  
**Free option:** Free online  
**Tool:** vLLM / HF TGI (vLLM quickstart docs)  

- [ ] (M) **Roofline analysis:** Estimate FLOPs and bytes for a matmul and attention; classify bound type.
- [ ] (M) **Quantization:** Int8 quantize a linear layer; measure error and speed.
- [ ] (M) **Serve a small model:** Serve an open model with vLLM; load-test with concurrent requests.
- [ ] (M) **Batching simulator:** Simulate static vs continuous batching throughput/latency.
- [ ] (M) **Latency budget doc:** Design an internal LLM service with p99 latency targets.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 58: Cloud for ML: GPU and spot instances, ECS, SageMaker basics, cost control

**Learn:** AWS EC2 accelerated computing docs; AWS SageMaker developer guide (training jobs); AWS ECS getting started  
**Free option:** Use spot instances; set budget alarms  
**Tool:** boto3 + SageMaker Python SDK (SageMaker Python SDK 'Use PyTorch with SageMaker')  

- [ ] (M) **Spot training with checkpoints:** Train on a spot GPU; resume after a simulated interruption.
- [ ] (M) **SageMaker training job:** Run your trainer as a SageMaker job; artifacts to S3.
- [ ] (M) **ECS service:** Deploy an inference container on ECS Fargate.
- [ ] (M) **Cost dashboard:** Tag resources and use Cost Explorer to report cost by project.
- [ ] (M) **Terraform GPU stack:** GPU instance + IAM + S3 in Terraform with auto-shutdown.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Metrics monitoring and alerting system
- [ ] **Week complete**

### Week 59: Fine-tuning (LoRA/QLoRA) and LLM evaluation

**Learn:** Raschka, Build a Large Language Model (From Scratch), ch6-7; Hu et al., LoRA paper; HF PEFT docs  
**Free option:** Colab free GPU  
**Tool:** Hugging Face PEFT (HF PEFT LoRA guide)  

- [ ] (M) **LoRA from scratch:** Implement a LoRA linear layer; merge weights after training.
- [ ] (M) **Classification fine-tune:** LoRA-tune a small LLM for financial sentiment; compare with W35 BERT.
- [ ] (M) **Instruction tuning:** Fine-tune on a small instruction dataset; evaluate before/after.
- [ ] (M) **QLoRA:** Repeat with 4-bit base model; compare memory and quality.
- [ ] (M) **Eval suite:** Held-out benchmark + LLM-judge with calibration.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **ML design:** Design model retraining and deployment (CI/CD for ML)
- [ ] **Week complete**

### Week 60: Distributed training: data, tensor, pipeline parallelism, FSDP

**Learn:** Hugging Face 'The Ultra-Scale Playbook'; PyTorch DDP and FSDP tutorials  
**Free option:** Free; can simulate on CPU with multiple processes  
**Tool:** torch.distributed (PyTorch DDP tutorial)  

- [ ] (M) **All-reduce from scratch:** Ring all-reduce with multiprocessing; verify correctness.
- [ ] (M) **DDP on CPU:** Train your GPT with DDP using 2-4 CPU processes (gloo).
- [ ] (M) **FSDP memory study:** Estimate memory per GPU for a 7B model under DDP vs FSDP vs ZeRO-3.
- [ ] (M) **Tensor parallel matmul:** Split a linear layer column/row-wise across processes.
- [ ] (M) **Pipeline schedule:** Simulate GPipe vs 1F1B bubble sizes.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Ad click event aggregation
- [ ] **Week complete**

### Week 61: Market microstructure: order books, market making, execution

**Learn:** Harris, Trading and Exchanges, ch4-7; Bouchaud, Bonart, Donier, Gould, Trades, Quotes and Prices (selected chapters)  
**Free option:** LOBSTER sample data (free samples)  
**Tool:** Python (event-driven simulation) (Python heapq and sortedcontainers docs)  

- [ ] (M) **Order-book simulator:** Extend your W49 engine with random order flow (Poisson arrivals).
- [ ] (M) **Spread decomposition:** Estimate effective/realised spread from trade and quote data.
- [ ] (M) **Market impact:** Fit square-root impact on simulated metaorders.
- [ ] (M) **Simple market maker:** Quote around mid with inventory skew; PnL and inventory plots.
- [ ] (M) **Order-flow imbalance:** Compute OFI and test its short-term predictive power.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 62: Kubernetes on EKS + Helm

**Learn:** kubernetes.io tutorials; AWS EKS Workshop (eksworkshop.com)  
**Free option:** kind or minikube locally (free) before EKS  
**Tool:** kubectl + Helm + Terraform EKS module (kubernetes.io 'Learn Kubernetes Basics')  

- [ ] (M) **Local cluster:** Deploy your inference container on kind/minikube.
- [ ] (M) **CronJob:** Run the daily feature job as a Kubernetes CronJob.
- [ ] (M) **Helm chart:** Package the app as a Helm chart with values per environment.
- [ ] (M) **EKS:** Provision EKS with Terraform; deploy the chart; tear down.
- [ ] (M) **Autoscaling:** Horizontal pod autoscaler under load test.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Hotel reservation system
- [ ] **Week complete**

### Week 63: Deep learning for time series and its pitfalls in finance

**Learn:** Nie et al., PatchTST paper ('A Time Series is Worth 64 Words'); FPP3 ch12 (advanced methods)  
**Free option:** Free online  
**Tool:** PyTorch (PyTorch tutorial on sequence models)  

- [ ] (M) **TCN:** Temporal convolutional network for volatility forecasting.
- [ ] (M) **PatchTST-lite:** Patch-based transformer on rolling windows.
- [ ] (M) **Baselines first:** Compare against GARCH, ridge and naive forecasts honestly.
- [ ] (M) **Walk-forward DL:** Walk-forward retraining with your trainer; avoid leakage in normalisation.
- [ ] (M) **Report:** When does deep learning beat simple models here? Evidence-based answer.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 64: Advanced financial ML: triple-barrier, meta-labeling, purged CV, feature importance

**Learn:** Lopez de Prado, Advances in Financial Machine Learning, ch3-4, 7-8  
**Free option:** Lopez de Prado's free SSRN papers on the same topics  
**Tool:** pandas (pandas performance tips (vectorisation, categoricals))  

- [ ] (M) **Dollar bars:** Build dollar/volume bars from tick or minute data; compare statistical properties.
- [ ] (M) **Triple-barrier labels:** Vectorised triple-barrier labeling.
- [ ] (M) **Meta-labeling:** Primary model + secondary model for sizing; compare F1.
- [ ] (M) **Purged k-fold:** Implement purged CV with embargo; compare with naive CV results.
- [ ] (M) **Feature importance:** MDI vs MDA vs single-feature importance with clustered features.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Distributed email service
- [ ] **Week complete**

### Week 65: RL in trading: optimal execution, market-making agents

**Learn:** Almgren & Chriss, 'Optimal Execution of Portfolio Transactions'; Dixon, Halperin, Bilokon, Machine Learning in Finance, RL chapters  
**Free option:** Almgren-Chriss paper is freely available  
**Tool:** Gymnasium + PyTorch (Gymnasium vector environments docs)  

- [ ] (M) **Almgren-Chriss:** Implement the closed-form trajectory; vary risk aversion.
- [ ] (M) **Execution env:** Gymnasium env for liquidating a position with impact.
- [ ] (M) **RL execution agent:** Train PPO/DQN; compare with Almgren-Chriss and TWAP.
- [ ] (M) **Market-making env:** Env on top of your W61 LOB simulator.
- [ ] (M) **RL market maker:** Train an agent; compare with the heuristic market maker.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 66: Performance: profiling, vectorization, Polars vs pandas, numba, asyncio

**Learn:** Gorelick & Ozsvald, High Performance Python 2e, ch2, 6, 9; Polars User Guide  
**Free option:** Polars and numba docs free  
**Tool:** Polars (source dive: lazy query plan) (Polars User Guide: lazy API and expressions)  

- [ ] (M) **Profile your backtester:** Find hotspots with cProfile/py-spy; speed up 10x.
- [ ] (M) **Polars port:** Rewrite your feature pipeline in Polars; benchmark vs pandas.
- [ ] (M) **Lazy query plan:** Print and explain the Polars optimized plan for your pipeline.
- [ ] (M) **numba:** JIT-compile a loop-heavy path-dependent function (e.g. drawdown); benchmark.
- [ ] (M) **Async downloader:** Fetch data for 500 tickers with asyncio + rate limiting.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: S3-like object storage
- [ ] **Week complete**

### Week 67: Convex optimization and portfolio construction

**Needs math week 87**  
**Learn:** Boyd & Vandenberghe, Convex Optimization, ch1-4 (selected); cvxpy docs  
**Free option:** Book free at stanford.edu/~boyd/cvxbook  
**Tool:** cvxpy (cvxpy 'Getting started' + portfolio optimization example)  

- [ ] (M) **QP portfolio:** Mean-variance with long-only, leverage and sector constraints in cvxpy.
- [ ] (M) **Transaction-cost aware rebalancing:** Add L1 turnover penalty; compare turnover.
- [ ] (M) **Factor risk model:** Build a factor covariance matrix; optimise with it.
- [ ] (M) **Black-Litterman:** Combine market equilibrium with your views.
- [ ] (M) **Robust optimisation:** Compare sensitivity of optimal weights to input noise.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 68: Capstone 5: market-making simulator on EKS


- [ ] (M) **LOB simulator service:** Package the simulator as a service.
- [ ] (M) **Agents:** Heuristic and RL market makers as pluggable strategies.
- [ ] (M) **Parallel experiments:** Run parameter sweeps as Kubernetes Jobs.
- [ ] (M) **Results:** Compare PnL, inventory risk, Sharpe across agents.
- [ ] (M) **Write-up:** Report with methodology and limitations.
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Real-time gaming leaderboard
- [ ] **Week complete**

### Week 69: Research copilot: an agent that writes and runs backtests in a sandbox

**Learn:** Claude Agent SDK documentation; Anthropic 'Building Effective Agents'  
**Free option:** All free  
**Tool:** Claude Agent SDK + Docker sandbox (Claude Agent SDK docs on tools and permissions)  

- [ ] (M) **Sandbox:** Run agent-generated code in a locked-down container with time/memory limits.
- [ ] (M) **Backtest tool:** Expose your backtester and data as tools with strict schemas.
- [ ] (M) **Research loop:** Agent proposes hypotheses, tests them, reports; you approve each run.
- [ ] (M) **Anti-overfit guard:** Track number of trials; apply deflated Sharpe ratio.
- [ ] (M) **Evals:** 20 research tasks with graders.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 70: Bayesian modeling and uncertainty

**Needs math week 98**  
**Learn:** McElreath, Statistical Rethinking 2e, ch2-4 and ch9; PyMC docs  
**Free option:** McElreath's lectures free on YouTube  
**Tool:** PyMC (PyMC 'Introductory overview')  

- [ ] (M) **Grid approximation:** Posterior for a coin by grid approximation.
- [ ] (M) **Metropolis from scratch:** Implement Metropolis-Hastings; compare with PyMC.
- [ ] (M) **Bayesian regression:** Bayesian beta estimate with uncertainty bands.
- [ ] (M) **Hierarchical alphas:** Partial pooling of fund/strategy alphas; compare with separate estimates.
- [ ] (M) **Posterior predictive check:** Check whether your model reproduces fat tails.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Payment system
- [ ] **Week complete**

### Week 71: Build a sharded, replicated KV store (Raft + partitioning)

**Learn:** MIT 6.5840 labs 3-4 descriptions (adapted to Python); DDIA ch6 and ch9 review  
**Free option:** Free online  
**Tool:** asyncio + your miniraft (MIT 6.5840 lab 4 (sharded KV) description)  

- [ ] (H) **Replicated KV on Raft:** Use your W38 miniraft to replicate a KV state machine.
- [ ] (M) **Shard controller:** Config service mapping shards to replica groups.
- [ ] (H) **Shard migration:** Move shards between groups without losing writes.
- [ ] (M) **Fault injection tests:** Random partitions/crashes; verify linearizability with your W38 checker.
- [ ] (M) **Design write-up:** Compare your design with DynamoDB/Spanner/CockroachDB.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 72: Risk: VaR/CVaR, stress tests, factor risk

**Learn:** Hull, Risk Management and Financial Institutions, ch12-14  
**Free option:** Jorion-style VaR notes; RiskMetrics technical document (free)  
**Tool:** NumPy + pandas (scipy.stats percentile and kde docs)  

- [ ] (M) **Three VaRs:** Historical, parametric and MC VaR for a portfolio; compare.
- [ ] (M) **Expected shortfall:** Compute CVaR; show why it's coherent and VaR is not (example).
- [ ] (M) **VaR backtest:** Kupiec test on rolling VaR forecasts.
- [ ] (M) **Stress scenarios:** Apply 2008/2020-style shocks to your portfolio.
- [ ] (M) **Risk decomposition:** Marginal and component risk by position and by factor.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Digital wallet
- [ ] **Week complete**

### Week 73: LLM signal extraction from text and alt-data

**Learn:** Araci, FinBERT paper; Anthropic API docs (batching, structured outputs)  
**Free option:** Free papers; small samples keep cost low  
**Tool:** anthropic SDK batch processing (Claude API docs: Message Batches)  

- [ ] (M) **Event extraction:** Extract events (guidance change, M&A, lawsuits) from headlines into a schema.
- [ ] (M) **Sentiment signal:** LLM vs FinBERT sentiment scores; correlation with next-day returns.
- [ ] (M) **Point-in-time data:** Ensure each text is timestamped and only used after publication.
- [ ] (M) **Cost/quality trade-off:** Compare model sizes on accuracy and cost per 1k documents.
- [ ] (M) **Signal evaluation:** IC, decay and turnover of the text signal.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 74: Bandits and online learning

**Learn:** Lattimore & Szepesvari, Bandit Algorithms, ch1-8 (selected); Sutton & Barto ch2  
**Free option:** Bandit Algorithms is free at tor-lattimore.com/downloads/book/book.pdf  
**Tool:** NumPy (—)  

- [ ] (M) **Epsilon-greedy vs UCB vs Thompson:** Compare regret on Bernoulli bandits.
- [ ] (M) **Non-stationary bandits:** Discounted/sliding-window UCB on drifting arms.
- [ ] (M) **Contextual bandit:** LinUCB on a synthetic recommendation task.
- [ ] (M) **Strategy allocation:** Use Thompson sampling to allocate capital across strategies with noisy returns.
- [ ] (E) **Book: Sutton & Barto ch2 exercises:** Pen-and-paper exercises.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **System design:** Alex Xu Vol 2: Stock exchange
- [ ] **Week complete**

### Week 75: Reliability and observability: CloudWatch, Prometheus/Grafana, SLOs, data quality

**Learn:** DDIA ch12; Google SRE Book ch4 (SLOs) and ch6 (monitoring)  
**Free option:** SRE book free at sre.google/books  
**Tool:** prometheus_client + CloudWatch (Prometheus Python client docs)  

- [ ] (M) **Instrument the pipeline:** Expose metrics with prometheus_client; Grafana dashboard.
- [ ] (M) **CloudWatch alarms:** Alarms on Lambda errors and pipeline staleness.
- [ ] (M) **SLOs:** Define SLOs for the daily data pipeline; compute error budget.
- [ ] (M) **Data quality checks:** Checks for missing tickers, stale prices, outliers; fail the pipeline loudly.
- [ ] (M) **Postmortem:** Write a blameless postmortem for a simulated outage.
- [ ] **LeetCode:** 3 problems from the NeetCode 250 list
- [ ] **Puzzles:** 5 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 76-79: Capstone 6: market research platform


- [ ] (H) **Ingest:** Kafka/serverless ingest -> S3 lake (Polars) -> Postgres feature store.
- [ ] (H) **Models:** Classical ML + transformer models with purged CV.
- [ ] (M) **Backtester:** Event-driven backtester with costs and risk report.
- [ ] (M) **Agent:** Agent that explains results and answers questions over research runs.
- [ ] (M) **Infra:** Everything in Terraform with monitoring and CI.
- [ ] (M) **Docs:** Architecture diagram + README + design decisions.
- [ ] **LeetCode:** 12 problems from the NeetCode 250 list
- [ ] **Puzzles:** 20 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**

### Week 80-81: Project write-ups


- [ ] (M) **Capstone write-ups:** Blog-style write-up for each capstone (problem, approach, results, lessons).
- [ ] (M) **Timed review:** 2 medium LeetCode problems in 45 minutes, 10 probability problems in 30 minutes, 1 design question
- [ ] **LeetCode:** 6 problems from the NeetCode 250 list
- [ ] **Puzzles:** 10 from brainstellar.com, or redo ones you missed
- [ ] **Week complete**
