# Introduction

This project is an existing pandas pipeline that builds per-customer features. Your task is to extend it with two new features. It helps you start solving the problem right away.

## Tools available to you.
- Python 3
- pandas and numpy (see `requirements.txt`)

## The task

- Read `prepare_orders` and `build_features` in `main.py`. They are the existing pipeline: do not change them.
- Choose two features from the pool in the problem statement, write each as a function that takes the prepared orders and returns a Series indexed by `customer_id`, and register them in `FEATURES` under their pool names.
- Fill in the `RATIONALE` dict with exactly two entries: feature name and a one-line reason.
- Output must have exactly one column per chosen feature, one row per customer, unrounded.

## Checking for correctness

- You can click on the `Run IO` button from the interview application, which will check your solution against some preconfigured inputs and show you the result.

## Running the project

- To run it on the sample data, issue the command `python main.py`. This reads `data/sample_input.csv`.
- To run it on another CSV with the same columns, issue `python main.py <path to csv>`.
- To run the sample tests, issue `python -m pytest tests`.
