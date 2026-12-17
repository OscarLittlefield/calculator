## Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

## How to run it
Run: ~/h-drive/calculator/run.sh Enter the first number, operator (+ - * /), then second number. The program prints Result: followed by the answer.

## How to test it
Run: ~/h-drive/calculator/check.sh

## Acceptance criteria of the batch calculator
Operation must be add, subtract, multiply, or divide.
Checks errors in the order of: UNKNOWN_OPERATION, INVALID NUMBER, DIVISION BY ZERO.

## Batch Calculator
A python3 calculator, imports from a csv file and outputs anothe csv file.
Builds from existing calculator.py

## How to run it
python3 batch_runner.py input.csv output.csv

## Docker
App can also be built and run inside a docker image.

Build a docker image:
docker build -t calculator .

Run:
docker run --rm calculator

Run pytest in docker:
docker run --rm --entrypoint pytest calculator -v

## Dependencies
python3 -m pip install -r requirements-dev.txt

## AI usage
AI was not used.