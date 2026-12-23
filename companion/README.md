# AWS AI study companion — offline first

Python 3.9+; Linux commands below run **from this `companion` folder**.
The offline scripts and tests use only the Python standard library. No account,
AWS credentials, package installation, or network access is needed for them.
All retrieval documents are short, original synthetic public toy material.
Tests use tiny letter-picking fixtures, not exam questions or real/private data.

## Local setup and offline path

```bash
cd AWS-AI-Study-Kit/companion
python3 -m venv .venv
source .venv/bin/activate
python offline_rag.py
python offline_rag.py --query 'water' --k 1
python offline_rag.py --query ''
python -m unittest discover -s tests -v
python bedrock_converse.py     # instructions only: no SDK import or AWS call
```

If the folder was downloaded elsewhere, use that folder instead of the absolute
`cd` path. A venv is optional for offline work: use `python3` directly if desired.
On a Linux installation without venv support, use your distribution's approved
Python/venv setup; do not install packages into global Python.

### What `offline_rag.py` actually demonstrates

It lowercases ASCII words, removes punctuation, and ranks the four documents by
the **count of distinct query words shared with each document**, breaking ties by
source ID. Only positive-overlap results are returned. It prints source IDs,
matched words, full evidence, and the score actually computed.

**No embeddings, no LLM, no generated answer.** This is the retrieval/evaluation
portion of a RAG teaching exercise, not a production RAG implementation. It has
no semantic understanding, stemming, safety filter, vector database, or answer
quality evaluation. Try `--query 'novels'` to see a vocabulary mismatch.
An empty/unmatched query produces no evidence, not an invented answer.

Four fixed evaluation cases define expected relevant source IDs in the code.
For each case, recall@k is the number of distinct expected IDs in the first k
results divided by the number of expected IDs. The printed mean is the unweighted
mean across those four cases. The default toy result is 1.00; this says nothing
about general-world retrieval quality or answer faithfulness. `--query` changes
the evidence display, **not** the fixed evaluation queries. `--k 1` exposes a
recall loss for the two-document `water` case. Nonpositive k is rejected.

## Quiz bank integration

The booklet's question bank is a separate deliverable, not invented by this kit.
`quiz.py` looks for `../question-bank.json` relative to **its own file**, regardless
of the shell's working directory. A missing bank produces a clear message and
exit status 2, not a traceback or an interactive prompt.

Once the bank exists:

```bash
python quiz.py --check
python quiz.py --domain '1' --limit 5 --seed 42
python quiz.py --bank /path/to/question-bank.json --check
python quiz.py --bank /path/to/question-bank.json --limit 10 --seed 42
```

`--domain` matches the domain after string normalization, so `--domain 1` works with the supplied numeric-domain bank. Omit it to use all domains.
`--limit` is a positive maximum. `--seed` (default 0) reproducibly shuffles the
selected questions without changing their options or modifying the bank.
Each completed answer immediately displays correctness and the explanation.
A final report groups completed answers by domain. Ctrl-D/Ctrl-C stops with a
partial report; `q` also quits unless Q is a displayed option.
`--check` validates the **whole bank**, without input, independent of filters;
it checks structure only, not the truth, exam relevance, or quality of content.

### Bank contract for the booklet author

Accepted top level: a nonempty question list, or an object with a `questions`
list. Other metadata is allowed. Each question requires:

- `id`: unique nonempty string or positive integer (normalized internally to a string).
- `domain`: nonempty string or positive integer (for example either `"1"` or `1`).
- `question`: nonempty prompt string.
- `options`: object mapping 2–26 single uppercase A–Z labels to nonempty strings.
- `answer`: exactly one of those labels, such as `"A"`.
- `explanation`: nonempty string shown after the answer.

Only single-answer multiple choice is supported. For a minimal **non-exam**
example of this schema, inspect `fixture()` in `tests/test_offline.py`. No bank
file is created or changed by either the quiz or the tests.

## Optional cloud path — can incur charges

Skip this section to remain entirely offline. `bedrock_converse.py` provisions
**no cloud resources**. It sends one fixed public toy prompt only after an
explicit `--invoke`. A profile may use SDK credential providers (including
already-configured role/SSO providers); there are no embedded keys. Credentials
are not created, displayed, or written, and `~/.aws` is not modified by this kit.
Profile resolution itself can run configured credential helpers or make network
requests, which is why even SDK import/session creation is behind `--invoke`.

Before opting in, independently review your account/model pricing, data policies,
Converse support, Region/model or inference-profile availability, IAM permissions,
and account limits. Use an **existing**, least-privilege authorized profile with
model invocation access. Do not put credentials or private data into these files.
This kit does not configure AWS authentication, grant permissions, or enable
models. Never treat a token cap, budget alert, or failed request as a hard
spending limit or a no-charge guarantee. No price or free-tier claim is made.

Inside the activated local venv only:

```bash
python -m pip install 'boto3[crt]'
export AWS_PROFILE=aws-ai-lab
export AWS_REGION=us-east-1
# Set this to an actual authorized Converse-compatible model/inference-profile ID:
export BEDROCK_MODEL_ID='REPLACE_WITH_YOUR_AUTHORIZED_ID'
python bedrock_converse.py           # still no call
# Only after replacing the placeholder and reviewing access, pricing, and policies:
python bedrock_converse.py --invoke  # explicit opt-in; can incur charges
```

`AWS_PROFILE` defaults to `aws-ai-lab`; `AWS_REGION` defaults to `us-east-1`.
A nonblank `BEDROCK_MODEL_ID` is required before the SDK can load. No API lists
models or checks access first. The call uses `bedrock-runtime` **Converse**,
`modelId`, `messages=[{"role":"user","content":[{"text": ...}]}]`, and
`inferenceConfig={"maxTokens":160}`. No explicit temperature is needed. The SDK
is configured for one total request attempt, a 5-second connection timeout, and
a 30-second read timeout; credential providers can have their own behavior.
There is no application retry loop. Output is untrusted model text; verify it.
SDK/service failures return status 1 with generic troubleshooting guidance;
raw exception text is suppressed so credentials/account details are not echoed.
Missing model ID or SDK returns status 2. Default safety instructions return 0.

Implementation references are linked in the booklet's Sources appendix: the
Bedrock Converse User Guide [19], Converse API reference [34], and Boto3
credential guide [28]. No copied research pages are required at runtime.
No live cloud invocation was used to verify this kit; the SDK boundary is tested
with an in-memory fake, including request shape, defaults, and failure redaction.

## Tests and cleanup

```bash
python -m unittest discover -s tests -v
# Finish using the local virtual environment, then remove only that local folder:
deactivate
rm -rf -- .venv
unset AWS_PROFILE AWS_REGION BEDROCK_MODEL_ID
```

Removing `.venv` only removes local dependencies. There are no cloud resources
from this kit to tear down; deleting local files does not reverse any inference
charges. Tests construct temporary JSON fixtures under this folder and remove
them automatically. No test needs AWS credentials or performs an AWS API call.
