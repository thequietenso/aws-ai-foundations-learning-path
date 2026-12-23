# Kennedy's AWS AI Study Kit

Start with **AWS-AI-Cloud-Engineering-Kennedy.pdf**. The PDF is the main booklet; it includes the learning path, all teaching chapters, guided exercises, the 60-question practice bank, explained answers, and 20 short-answer reviews.

## Your route

1. Cloud foundations and safe AWS account use.
2. Linux terminal setup, temporary sign-in, named profiles, and Python SDKs.
3. Private S3 buckets, permissions, transfers, versioning, and cleanup.
4. AI/ML fundamentals, managed AI services, Bedrock, prompting, and RAG.
5. Responsible AI, evaluation, deployment, monitoring, agents, and production design.
6. AIF-C01 foundation exam revision, followed by deeper engineering practice.

The advanced chapters are a learning bridge, not comprehensive preparation for an associate certification. The booklet documents conflicting information on AWS's engineering-exam transition page; verify the precise version and delivery status before booking.

## Files

- `AWS-AI-Cloud-Engineering-Kennedy.pdf` — printable booklet with contents and source references.
- `AWS-AI-Cloud-Engineering-Kennedy.md` — editable/searchable manuscript.
- `question-bank.json` — original single-best-answer practice questions for the terminal quiz.
- `review-questions.md` — 20 discussion/practical questions with model answers and references.
- `study-tracker.csv` — 14-week plan with room for progress notes.
- `companion/README.md` — detailed setup and safety instructions.
- `companion/quiz.py` — interactive, explained-answer quiz.
- `companion/offline_rag.py` — small lexical retrieval/evaluation demonstrator; no embeddings or LLM.
- `companion/bedrock_converse.py` — optional, explicitly gated cloud inference example.
- `companion/tests/test_offline.py` — local tests, including bank integration and no-cloud default paths.

## Start without an AWS account

Unzip the archive, open a terminal in `AWS-AI-Study-Kit/companion`, then run:

```bash
python3 offline_rag.py
python3 quiz.py --check
python3 quiz.py --limit 10 --seed 7
python3 -m unittest discover -s tests -v
```

These offline commands use the Python standard library. For cloud configuration, read chapters 3-6 before making changes. `python3 bedrock_converse.py` only prints instructions by default; an actual invocation requires `--invoke`, an authorized profile, a supported model identifier, dependencies, and acceptance of possible charges.

## Boundaries

No AWS resources were provisioned or AWS APIs invoked while preparing this kit. Local tests do not establish live cloud access or interoperability with your account. The PDF's shell/Python snippets were syntax-checked; cloud exercises require account-specific verification and can incur charges. Official documentation was researched on 23 December 2026; re-check mutable details before spending money or scheduling an exam.

Questions are original learning material, not official AWS exam questions or exam dumps. This bank does not simulate all official question types and cannot predict an AWS scaled score. No pass guarantee is made.

WhatsApp delivery was not completed; use the attached PDF or archive to forward the files yourself if needed.
