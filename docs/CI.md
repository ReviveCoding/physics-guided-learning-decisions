# Evidence verification

The [evidence workflow](../.github/workflows/ci.yml) runs on every push, pull request and tag push. It can also be started manually. The job uses Ubuntu 24.04 and Python 3.12, with action revisions fixed to full commit hashes. [Workflow runs and their receipts](https://github.com/ReviveCoding/physics-guided-learning-decisions/actions/workflows/ci.yml) are available in GitHub Actions.

## Local execution

Run from the repository root in a Python 3.12 environment. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md#2-recompute-the-saved-data-audit) for environment setup:

```sh
python -m pip install -r requirements-ci.txt
bash -n tools/restore_latest.sh
python -m unittest discover -s tests -p 'test_restore_checkpoint.py'
python tools/verify_evidence.py --study-dir study --report build/verification.json
python tools/verify_publication.py --repo-dir . --report build/publication.json
```

The verification dependencies are NumPy 2.3.5, SciPy 1.17.0 and threadpoolctl 3.6.0. A C compiler, GPU, simulator process and fitted-model loading are unnecessary for this verification.

## Scope

The verifier checks every file listed in `study/CONTENTS_SHA256.json` and rejects missing, changed or unlisted study files. The manifest covers the current distributed study, including its code. It excludes its own file to avoid a circular digest. Any deliberate study edit requires regenerating the manifest after the edit.

Every study JSON file is parsed with duplicate keys and non-finite JSON constants rejected. Every NPZ member is read with `allow_pickle=False`. The study's Python sources and the verification script are compiled without execution or bytecode output.

The verifier copies the study into a temporary directory and executes `study/code/audit.py`. It supplies an empty baseline directory so historical seed checks use the bundled `historical_registry.npz`. The audit regenerates 223 named checks from the saved evaluation data, including decision outcomes, paired contrasts, bootstrap bounds, conditional binomial bounds, seed separation and allocation budgets. Its report must match the saved audit exactly, with every check true and no failures. The regenerated diagnostics must have the same structure and values as the saved diagnostics. Floating-point diagnostics use the audit's absolute and relative tolerance of `1e-10`; the receipt also records whether they match exactly.

The source study is checked again after execution to confirm that its files have not changed. GitHub Actions retains the machine-readable evidence and publication receipts for 30 days.

## Publication files and links

The publication verification command uses the Python standard library to verify `docs/reports/PUBLICATION_SHA256.json`. The manifest covers every report file except itself. Required formats are PDF, Word and Markdown for both the comprehensive technical report and the resume brief. The checker validates exact manifest coverage, SHA-256 digests, PDF signatures and Word archive integrity. It rejects unsafe paths and symbolic links.

It also resolves relative Markdown file links in the repository README, release notes and current documentation. External web links and in-page fragments are outside that check. The receipt is written to `build/publication.json`, outside the report tree. These checks validate publication packaging; the methods and scientific interpretation are documented in the reports and underlying evidence.

## Recovery tooling checks

CI checks the syntax of `tools/restore_latest.sh` and runs `tests/test_restore_checkpoint.py` through the standard-library `unittest` runner. These focused tests exercise the recovery helper with local fixtures. They do not restore the original multi-gigabyte payload, load the inherited experimental models or train new models. A complete portable restoration and its current-code receipts remain separate from these CI checks. See [PORTABILITY.md](PORTABILITY.md) for that procedure.

## Interpretation

A passing run verifies the integrity and internal consistency of the distributed evidence and independently recomputes the v0.16 audit. It does not repeat model fitting, simulator generation, the full historical replay, or the earlier 47-check baseline evaluation. The audit includes a check of that baseline's recorded receipt. Historical replay receipts remain records of their original executions.

Changing a checksum manifest cannot establish that a revised scientific result is valid. Changes to protocols, source code or saved evidence require review of the corresponding methods and claims.
