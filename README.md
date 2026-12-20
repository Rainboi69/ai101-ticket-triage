# AI101 – Ticket Triage System

## Project Overview

This project is a beginner AI learning exercise that demonstrates how a rule-based system can automatically classify customer support tickets into categories.

The system analyzes ticket text, identifies keywords, and routes each ticket to the appropriate support category.

The project explores rule-based AI, keyword matching, rule priority, training and test datasets, accuracy measurement, and baseline comparisons.

## Ticket Categories

The router currently supports four categories:

- **Billing** – Payment problems, invoices, refunds, and billing questions.
- **Account Support** – Password, login, and account access issues.
- **Bug** – Application errors, freezing, and crashing.
- **Other / Needs Review** – Tickets that do not match an existing rule.

## Project Structure

```text
ai101-ticket-triage/
│
├── router.py       # Ticket classification rules
├── tickets.py      # Training and test datasets
├── evaluate.py     # Accuracy and baseline evaluation
├── .gitignore      # Files excluded from Git
└── README.md       # Project documentation
```

## How It Works

1. The ticket text is converted to lowercase.
2. Punctuation is removed.
3. The text is separated into individual words.
4. Keyword rules are checked in order.
5. The first matching rule determines the category.
6. Tickets that do not match a rule are sent to Other / Needs Review.

Rule order matters because the first matching rule takes priority.

## Evaluation

The project uses separate training and test datasets to evaluate classification performance.

| Measurement | Result |
|---|---:|
| Training tickets | 16 |
| Training accuracy | 100% |
| Test tickets | 8 |
| Test accuracy | 62.50% |
| Baseline training accuracy | 25% |
| Baseline test accuracy | 37.50% |

### Majority-Category Baseline

A simple baseline predictor always selects the most common category in the training dataset.

The training dataset contains four tickets in each category, resulting in a four-way tie. The current implementation selects Billing because it is the first category encountered.

The rule-based router performs better than this baseline on the test dataset.

## Running the Project

### Requirements

- Python 3
- No external Python packages required

### Run the ticket router

```bash
py router.py
```

### Run the evaluation

```bash
py evaluate.py
```

The evaluation displays training accuracy, test accuracy, baseline accuracy, and test misclassifications.

## Concepts Demonstrated

This project demonstrates:

- Rule-based AI
- Keyword matching
- Text preprocessing
- Rule priority
- Training versus test data
- Classification accuracy
- Majority-category baselines
- Error analysis
- Generalization to unseen examples

## Future Improvements

Potential improvements include:

- Expanding keyword coverage.
- Handling alternative wording and abbreviations.
- Improving rule conflict resolution.
- Creating structured error reports.
- Testing with larger datasets.
- Comparing rule-based classification with machine learning approaches.

## Learning Objective

The goal of this project is to understand how simple rule-based AI systems make decisions, how their performance is measured, and why testing with unseen data is important.

This is an educational project developed as part of AI101.
