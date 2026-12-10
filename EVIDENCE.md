# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 001962cfc2ad4e63eb5f0a9ae5d4291346597433
- Reused lab files, tests and examples: calculator.py, test_calculator.py, run.sh, check.sh
- Feature branch and PR: coursework, https://github.com/OscarLittlefield/calculator/pull/5, evidence/pr-coursework.png
- Self-review: Existing lab tests remained unchanged, no secrets or temporary files were staged.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1, R5, test_calculator:test_divide_zero
- Expected result and actual failure: Should return "Error" but instead fails due to lack of division by zero detection
- Before/fix commits: 
f1a0ae539fa2b565be3060fa45d9b9a939a153dd
6e78c6d1f6cab129517d1f551bb204d7ce084e39
- Failing/passing local runs: 
python3 -m pytest -v > evidence/local-before.txt 2>&1
python3 -m pytest -v > evidence/local-after.txt 2>&1
- Failing/passing CI runs: 
ci-failure.png
ci-pass.png
- CI diagnosis: Triggered by push on coursework
- Cause and implementation fix: Added non-working division by zero check, then fixed by checking if second arguement is 0

## 3. Repeatable checks and local hook

- Common check script: 
./check.sh
- Prerequisites and hook installation: Requires python3 and pytest to be installed
- Blocked commit attempt: evidence/hook-fail.txt
- Permitted commit after the fix: evidence/hook-pass.txt,  3b33ab717c4b4c0c62cec3f9548f4697c0ebf279
- Hook limitations and independent CI checks:
Not shared with clones as its not tracked by git so contributors don't automatically get the hook.
Independent CI checks are important because it means someone without a hook is still stopped.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs:
python3 batch_runner.py data/normal.csv results.csv
resultNormal.csv
resultMixed.csv
- Container build/run commands and image tag:
docker build -t batch-calculator:v1 .
docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/results:/app/results" batch-calculator:v1 data/normal.csv results/normal-results.csv
- Input/output transfer:
Files give to docker through bind mounts meaning you can access without manually typing it. Output directory is mounted so that the docker can output to the file system.
- Mixed-run interpretation:
evidence/docker-with-errors.png
evidence/docker-working.png
- Python version and Docker environment:
python 3.12-slim
podman 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run:
bcf0b54ef52c2ce54ec647edd015341090a8c006
evidence/docker-commit.png
- Test gate, image build and smoke-test outcomes:
evidence/smoke-pass.png
Adjusted docker to include pytest and test files.
build: docker build -t calculator .
run image: docker run --rm --entrypoint pytest calculator -v
Running image with smoke_test: evidence/smoke-docker.png
- Smoke fixture and expected-output check:
Smoke tests use pytest to check multiple of the calculator functions at the same time.
process_calculation is called with a variety of different inputs and he results are then validated
- Failure handling:
Added failure condition to the docker file to stop image creation if a failure occurs
evidence/docker-tests-image.png

## 6. Reproduction notes

- Checkout tested during development:
446165506d68fbbed766ca90c1e7cfd150b9c10e

- Documented setup and commands tried:
Dependencies: python3 -m pip install -r requirements-dev.txt
Tests: python3 -m pytest -v
Build docker: docker build -t calculator .
Run app in docker: docker run --rm calculator
Run tests in docker: docker run --rm --entrypoint pytest calculator -v
README found in same directory as this.

- Outcome and any limitations:
Application passes tests locally on python and on a docker.
Automated tests check the calculator's functions input validation and errors.

Docker image is built and runs, and the GitHub CI workflow also runs both the docker and python tests automatically when changes are pushed.

Limitations of the program include: python, docker, and other dependencies are needed to be installed. Docker requires internet when downloading the image.


The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
