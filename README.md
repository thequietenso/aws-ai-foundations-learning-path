# AWS AI foundations learning path

A practical AWS learning path for people comfortable with Python and the Linux command line who want to build cloud and AI skills.

The material starts with account safety, terminal configuration, IAM, and private S3 buckets, then moves into foundation models, Bedrock, RAG, machine learning workflows, evaluation, and production design.

## New to AWS? Start here

Read [the simplified weekly plan and account-from-zero setup guide](WEEKLY-PLAN-AND-ACCOUNT-SETUP.md) **before** the original CLI examples. It explains what to learn and practise each week, how to create an account before creating the local `aws-ai-lab` profile, and how the current new/advanced sign-up experiences differ. The guide does not require permanent access keys or an existing account. A [printable PDF supplement](AWS-Simplified-Weekly-Plan-and-Setup.pdf) and [expanded CSV tracker](study-tracker.csv) accompany it.

The original booklet and ZIP remain unchanged; use this supplement for the updated beginner setup sequence and weekly schedule. Offline alternatives are supplied for every week.

## Read or download

- [Read the 70-page PDF booklet](AWS-AI-Cloud-Engineering-Kennedy.pdf)
- [Download the complete study kit ZIP](downloads/AWS-AI-Study-Kit-Kennedy.zip?raw=true)
- [Read the editable manuscript](AWS-AI-Cloud-Engineering-Kennedy.md)
- [Review 20 short-answer questions and model answers](review-questions.md)
- [Open the 14-week study tracker](study-tracker.csv)

The booklet and practice materials are preserved from the original study kit. This README provides a GitHub entry point; the downloadable ZIP contains the original kit layout.

## What's included

- A flexible 14-week learning plan and 18 teaching chapters.
- AWS CLI setup, temporary sign-in, named profiles, regions, and Python SDK configuration.
- S3 buckets, object keys, permissions, transfers, versioning, lifecycle, and cleanup.
- AI/ML fundamentals, managed AI services, Bedrock, prompting, and RAG.
- Responsible AI, evaluation, deployment, monitoring, and agent concepts.
- 60 original single-best-answer practice questions with explanations.
- 20 short-answer questions with model answers.
- A terminal quiz, an offline retrieval exercise, and a gated optional Bedrock example.

The foundational exam-revision material targets **AWS Certified AI Practitioner (AIF-C01)**. Advanced chapters are a learning bridge, not comprehensive preparation for an associate certification.

## Start locally without an AWS account

Requirements: Git and Python 3.9 or later. The offline scripts use only the Python standard library; neither AWS credentials nor an AI subscription is required.

```bash
git clone https://github.com/thequietenso/aws-ai-foundations-learning-path.git
cd aws-ai-foundations-learning-path/companion

python3 offline_rag.py
python3 quiz.py --check
python3 quiz.py --limit 10 --seed 7
python3 quiz.py --domain 3 --limit 10
python3 -m unittest discover -s tests -v
```

The quiz explains each completed answer and reports results by domain. Questions are stored in [`question-bank.json`](question-bank.json). Read the [companion instructions](companion/README.md) for additional options and the optional cloud path.

`offline_rag.py` is a lexical retrieval/evaluation demonstrator over four synthetic documents. It does not use embeddings or an LLM and is not a production RAG application.

## Optional AWS work and cost safety

The S3 and Bedrock exercises are optional cloud work. Read the account, permission, pricing, and cleanup sections before using them.

```bash
# Instructions only; does not load the SDK or invoke AWS.
python3 bedrock_converse.py
```

A real Bedrock request requires explicit `--invoke`, a supported model identifier, an authorized profile, and optional dependencies. Cloud requests and supporting resources can incur charges. Output-token caps and ordinary budget notifications are not universal spending guarantees.

No AWS account was accessed, AWS API invoked, or cloud resource provisioned while preparing or verifying the offline kit. Live cloud examples have not been validated against a learner's account.

## Contents

```text
AWS-AI-Cloud-Engineering-Kennedy.pdf   Main booklet
AWS-AI-Cloud-Engineering-Kennedy.md    Editable manuscript
START-HERE.md                        Original kit introduction
question-bank.json                   60-question quiz bank
review-questions.md                  20 short-answer reviews
study-tracker.csv                    14-week progress tracker
companion/
  README.md                          Detailed instructions
  quiz.py                            Terminal quiz
  offline_rag.py                     Offline retrieval exercise
  bedrock_converse.py                Optional cloud example
  tests/test_offline.py              Offline test suite
downloads/
  AWS-AI-Study-Kit-Kennedy.zip         Complete downloadable kit
```

## Verification and limitations

The offline suite passed **17 tests**, including the delivered question bank and safe default paths. The same commands are checked again from a separate source export before publication. PDF layout and question counts were checked; cloud examples were not executed.

Official-source research is dated **23 December 2026**. Use the booklet's Sources appendix to verify mutable service details, model access, costs, and exam requirements. The booklet flags conflicting information on the engineering-exam transition page rather than guessing a booking version.

The questions are original study material, not official AWS exam questions or exam dumps. The bank does not cover every official question type, predict an AWS scaled score, or guarantee a pass. This independent resource is not an AWS publication or endorsement.

## Feedback

Use GitHub Issues for unclear explanations, incorrect examples, broken commands, or suggested exercises. Include the chapter or question ID and a relevant official source. Do not include credentials, tokens, account identifiers, or private documents.

## Credits and license status

Curated and shared by [@thequietenso](https://github.com/thequietenso), with AI assistance in preparing the booklet and practice kit. Official references are credited in the study materials. No additional license has been selected for this publication.
