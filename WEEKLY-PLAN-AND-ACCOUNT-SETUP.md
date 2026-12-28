# AWS AI: a simpler weekly plan and account setup

For Kennedy: comfortable with Python and Linux, starting AWS from zero.

**Start here before the original booklet.** This guide replaces the original short weekly schedule and fills in the missing account-creation step. The original booklet and ZIP are unchanged. AWS setup documentation checked on 28 December 2026; screen labels and availability can change.

## 1. What `aws-ai-lab` actually means

You do not already need to own something called `aws-ai-lab`. It is a **local profile name you choose**: a label that tells the AWS command-line tool which sign-in session and settings to use. You create that profile during sign-up or sign-in. [1] [3]

| Term | Plain meaning |
| --- | --- |
| AWS account | The cloud environment that owns resources and has billing attached. |
| Project (new AWS experience) | AWS's grouping for a project account and collaboration settings. It is not your local CLI profile. |
| Identity | Who signs in, such as your AWS Builder ID in the new experience or an IAM identity in an advanced account. |
| Credentials | The proof AWS uses to authenticate a request. For the browser-based path below, AWS supplies temporary credentials. |
| CLI profile | A local named collection of sign-in and configuration settings. We use the name `aws-ai-lab`. |
| Region | The AWS location used for regional resources. With the new experience, use the region assigned to your project. |

The same local profile name can be used on different computers, and different people can independently use the same name. It is not a globally registered account name or a password. [1] [3]

**Your order is: create an AWS account/project -> complete browser sign-in -> save the session under `aws-ai-lab` -> verify it -> attempt a cloud lab.** You can study and run the offline exercises before doing any of this.

## 2. A manageable weekly routine

My suggested pace is four sessions of about one hour each per week. This is a study suggestion, not a deadline. Repeat a week if its checkpoint is still unclear.

1. **Session 1 - Understand:** read the listed booklet chapter(s); write five plain-language notes.
2. **Session 2 - See an example:** follow one worked example or draw the process.
3. **Session 3 - Practise:** complete the week's one main task.
4. **Session 4 - Review:** explain the checkpoint without looking; answer practice questions and record why you missed any.

**OFFLINE** means no AWS account is required. **OPTIONAL CLOUD** means you may use a real account after checking access, price, and cleanup. **DESIGN ONLY** means write or draw the solution without deploying it. Every week has a no-account alternative. Do not activate paid resources merely to keep up with this schedule.

### Week 1 - Understand AWS before creating anything

- **Learn:** what a cloud account is; what a region is; how storage, compute, and databases differ; what you secure versus what AWS secures.
- **Read:** booklet chapters 2 and 3.
- **Practise - OFFLINE:** draw a Python application that reads files from S3, runs code, and returns a response. Label where data lives and who may access it. Write a short cost and cleanup checklist.
- **Done when:** you can explain account, region, S3, permissions, and shared responsibility in your own words.

### Week 2 - Create your account and connect the terminal

- **Learn:** account versus identity versus credentials versus profile; browser-based temporary credentials; how to verify your active account and region.
- **Read:** section 4 of this guide first, then booklet chapter 4.
- **Practise - OPTIONAL CLOUD:** follow the account-from-zero walkthrough below. Create `aws-ai-lab`, run the identity check, and confirm the project region.
- **No-account alternative:** draw the sign-up/sign-in sequence and annotate each command without running authenticated commands.
- **Done when:** either you have verified the correct account and region, or you can explain precisely which prerequisite is still missing. No keys or passwords belong in your code or notes.

### Week 3 - Store and retrieve a file with S3

- **Learn:** bucket, object, object key, and prefix; upload versus download; why a private bucket is the default for these labs.
- **Read:** booklet chapter 5.
- **Practise - OPTIONAL CLOUD:** use one tiny invented text file: upload, list, download, compare the downloaded file, then remove the test objects and bucket using the chapter's cleanup steps.
- **No-account alternative:** use a local directory as a rough analogy for a bucket and describe where that analogy breaks down.
- **Done when:** you can explain the complete file round trip and confirm whether anything remains in the cloud.

### Week 4 - Use Python safely with cloud data

- **Learn:** what Boto3 does; how Python selects a profile; the difference between bucket and object permissions; basic versioning and lifecycle ideas.
- **Read:** booklet chapter 6.
- **Practise - OPTIONAL CLOUD:** run the small Boto3 listing/reading exercise against your own synthetic data, after checking its allowed prefix and permissions.
- **No-account alternative:** read the example line by line and write its expected inputs, outputs, and three possible failures. Draft a least-privilege policy on paper; do not claim it was enforced.
- **Done when:** you can explain how the script authenticates, what data it needs, and why an AccessDenied error is not fixed by adding random broad permissions.
- **New-experience caveat:** its managed access defaults differ from a fully controlled account. Treat custom IAM-policy enforcement as a design exercise unless you deliberately choose an account setup that supports the controls you need. [2]

### Week 5 - Learn the AI/ML building blocks

- **Learn:** classification, regression, clustering, training versus inference, and when ordinary Python rules are better than AI. Learn training/validation/test splits, precision, and recall at an introductory level.
- **Read:** booklet chapters 7 and 8.
- **Practise - OFFLINE:** classify ten invented business problems by the kind of solution they need and justify each choice. Review five domain-1 quiz questions.
- **Done when:** you can choose an approach from the problem instead of choosing a service first.

### Week 6 - Understand foundation models and write useful prompts

- **Learn:** foundation model, token, context window, hallucination, zero-shot versus few-shot prompting, and prompting versus fine-tuning.
- **Read:** booklet chapter 9.
- **Practise - OFFLINE:** write two prompts for the same task and a five-item test set with an expected-answer rubric. You do not need to call a model to design a fair comparison.
- **Done when:** you can describe what makes one prompt better using testable criteria, not just whether it sounds impressive.

### Week 7 - Understand a Bedrock API request

- **Learn:** what Bedrock provides; model identifiers; model and region availability; request/response structure; inference costs and token limits.
- **Read:** booklet chapter 10.
- **Practise - OFFLINE FIRST:** run `python3 bedrock_converse.py` from `companion/` without `--invoke`; inspect the explanation and code. An actual model call is optional and requires the chapter's access, region, pricing, and explicit-invocation checks.
- **Done when:** you can explain what would be sent, how authentication works, and what could fail. Do not copy the booklet's example region over your project's assigned region. [1]

### Week 8 - Understand retrieval-augmented generation (RAG)

- **Learn:** retrieving evidence versus generating an answer; chunks; embeddings at a conceptual level; citations; measuring whether the right documents were retrieved.
- **Read:** booklet chapter 11.
- **Practise - OFFLINE:** run `python3 offline_rag.py` from `companion/`; inspect the retrieved document IDs and evaluation results. Try a question with no supporting evidence.
- **Done when:** you can explain why this supplied lexical retriever is not itself a complete LLM-powered RAG application.

### Week 9 - Protect data and evaluate AI responsibly

- **Learn:** privacy, sensitive data, bias, prompt injection, grounded answers, human review, and least privilege.
- **Read:** booklet chapter 12.
- **Practise - OFFLINE / DESIGN ONLY:** write a one-page safety checklist for a document assistant: permitted data, who may read it, what counts as a supported answer, when the system must refuse or escalate, and how you will test it.
- **Done when:** you can distinguish a model-quality problem from an access-control or data-handling problem.

### Week 10 - Consolidate the foundations

- **Learn:** revisit weak topics rather than adding new services. Practise explaining why the wrong options in a question are wrong.
- **Read:** booklet chapters 17 and 18 and the short-answer reviews.
- **Practise - OFFLINE:** take ten mixed questions per session; keep an error log with the topic, your mistaken assumption, the correct explanation, and a later retest. Finish the supplied 60-question bank across multiple sessions, not all at once.
- **Done when:** you can explain your answers and complete the foundation checkpoints. A good result on this original practice bank alone does not establish readiness for an official exam.

### Week 11 - Build a traditional machine-learning baseline

- **Learn:** cleaning data; leakage; a simple baseline; choosing a metric; training versus evaluation; where SageMaker AI fits.
- **Read:** booklet chapter 13.
- **Practise - OFFLINE:** use a tiny invented dataset, define a simple baseline, and document how you would split and evaluate it. A real SageMaker job is not required.
- **Done when:** your plan states what success means and prevents test information from leaking into training.

### Week 12 - Design an application workflow

- **Learn:** API Gateway, Lambda, queues, and Step Functions at a high level; batch versus online inference; VPC and subnet basics; infrastructure as code.
- **Read:** booklet chapter 14.
- **Practise - DESIGN ONLY:** draw an upload -> validate -> process -> store-result workflow. Mark the permissions, failure paths, and one retry-safe operation. Do not deploy a large service stack just to learn the vocabulary.
- **Done when:** you can explain each component's purpose and what happens if a processing step runs twice.

### Week 13 - Learn production habits

- **Learn:** logs and metrics; latency and cost; retries and backoff; rate limits; rollback; data drift; why an AI agent's tool permissions matter.
- **Read:** booklet chapter 15.
- **Practise - OFFLINE / DESIGN ONLY:** add a failure-handling table to last week's architecture, plus a release checklist, cost inventory, rollback procedure, and cleanup list.
- **Done when:** you can explain what you would monitor and how you would stop or recover from a bad release.

### Week 14 - Finish one small portfolio project

- **Learn:** how to explain an engineering decision with evidence and limits.
- **Read:** booklet chapter 16 and your error log.
- **Practise:** choose one project, not all three. No-account choice: improve the offline retrieval demonstrator with more synthetic documents, extra evaluation cases, and a clear README. Cloud choice: a small private S3 data workbench after cost/access checks. Record what actually ran and what remains design-only.
- **Done when:** someone else can follow your instructions, reproduce the demonstrated result, and understand the limitations. Revisit missed questions and check the current official exam guide before deciding whether to book.

**Priority:** weeks 1-4 build cloud confidence; weeks 5-10 build AI foundations; weeks 11-14 are the engineering extension. Completing the extension is useful, but not a claim of advanced-certification readiness.

## 3. Choose the right AWS sign-up route

AWS currently documents two sign-up experiences. They are different enough that one account-creation tutorial does not fit both. [2]

- **Sign up for AWS (new): recommended here for the easiest start.** It creates a preconfigured project/account and supports AWS Builder ID with email or an existing Google, GitHub, Apple, or Amazon login. It manages important access defaults and has project-region and feature restrictions. It does not create the traditional root-user email identity described in many older tutorials. [1] [2]
- **Sign up for AWS (advanced): more setup and more control.** This is the conventional standalone-account path, with a root identity and the ability to configure the broader IAM/networking controls yourself. It fits learners who specifically want to reproduce those advanced administration labs. Protect root with MFA, establish an appropriate day-to-day non-root identity, and avoid root access keys. [2] [4]

These are account-setup choices, not two different meanings of `aws-ai-lab`. Also, the **advanced sign-up experience** and the **Paid Plan** are different concepts. Do not upgrade or activate features without reviewing the actual plan, billing, and consequences shown to you. [1] [2] [4]

If your screen uses a different flow, do not guess at fields or invent credentials. Pause and identify which route you are using. You can continue all OFFLINE work while resolving account setup.

## 4. Account setup from zero: the beginner route

### Step A - Check the CLI; installation does not create an account

Run this version check; it does not sign you in:

```bash
aws --version
```

- Version **2.41.0 or later:** use the `aws signup` route below. [1]
- Version **2.32.0 through an earlier version than 2.41.0:** use the browser sign-up fallback through `aws login`, explained below. [1] [3]
- Older version, AWS CLI version 1, or `command not found`: install/update AWS CLI v2 using the official Linux instructions [5], including the correct CPU architecture and download-verification steps. Then run the version check again. Do not use a guessed installer or the Python `awscli` package as a substitute for these CLI v2 instructions.

### Step B - Start account creation and create the named profile

For CLI 2.41.0 or later:

```bash
aws signup --profile aws-ai-lab
```

Here `aws` is the command-line tool, `signup` starts account creation in your browser, and `--profile aws-ai-lab` tells it where to save the resulting session/configuration. You type `aws-ai-lab` exactly as a label; you do not replace it with an account ID, email, password, or access key. [1]

In the browser:

1. Choose a sign-up/login method you control and complete the requested verification yourself.
2. Review contact, account-plan, eligibility, and any payment requirements carefully. Enter payment information only into AWS's own secure form, never in a chat or project file. A temporary verification hold may apply. [1]
3. If eligible, stay on the Free Plan for the initial learning exercises. If AWS only offers a Paid Plan or an upgrade, stop and review the cost commitment before accepting. Continue offline if you do not want to pay. Do not assume every feature or model is free. [1] [6]
4. Finish account creation, then select the new project on the AWS sign-ins page to authorize the CLI. Keep the terminal command running while you finish. [1]
5. Return to the terminal and wait for completion. For `aws signup`, the CLI normally sets the profile's region to your project's region. [1]

**Older supported CLI fallback:** run the following instead; in the browser choose **Continue to sign in**, then **Sign up**, complete account creation, and select the new project. This is an alternative to the command above, not a second account to create. Confirm the region manually afterward. [1]

```bash
aws login --profile aws-ai-lab
```

If browser sign-up finishes but the CLI times out, do not create another account. Run the login command again and select the project you already created. [1]

### Step C - Secure the sign-in

Configure MFA for the sign-in method you chose. With an email/password AWS Builder ID, use the MFA settings in AWS Settings. If you used Google or GitHub, protect that provider account with its own two-factor authentication. Follow the corresponding AWS instructions and retain secure recovery options; do not save codes, recovery material, passwords, or keys in this repository. [7]

### Step D - Verify account, profile, and region

Run:

```bash
aws configure list-profiles
aws sts get-caller-identity --profile aws-ai-lab
aws configure get region --profile aws-ai-lab
```

The profile list should include `aws-ai-lab`. The identity call returns the actual account/identity identifiers; compare them with your selected project/account rather than copying example output. No example identity output is supplied here because yours must come from AWS. [1] [3]

Find your project's region in AWS Settings and compare it with the last command. **Do not blindly set `us-east-1` just because the older booklet used it in an example.** If the profile is missing a region or has the wrong one, set it to your actual project region, then check it again. [1] [2]

```bash
# First replace YOUR_PROJECT_REGION with the region shown for your project.
# This placeholder is not a real region; do not run it unchanged.
aws configure set region YOUR_PROJECT_REGION --profile aws-ai-lab
aws configure get region --profile aws-ai-lab
```

The identity check confirms authentication and shows who you are. It does not establish that S3 or a particular Bedrock model is authorized, supported, or within a free allowance. Check each lab's separate prerequisites. [1] [2] [6]

### Step E - Use the profile with the booklet's Python examples

For a single terminal session, after verifying the region above:

```bash
export AWS_PROFILE=aws-ai-lab
export AWS_REGION="$(aws configure get region --profile aws-ai-lab)"
```

Do not continue if `AWS_REGION` is empty or differs from your project's region. Set it correctly first. These variables select the session and region; they are not secrets and they do not create an AWS account or generate credentials. The exports last for this shell session.

The original examples read `AWS_PROFILE` and `AWS_REGION`; this selects your new profile instead of relying on their example defaults. If using Python with this browser-login route, follow the booklet's SDK environment steps, including its current `boto3[crt]` dependency guidance. The offline quiz and retriever do not need that dependency.

### Step F - Return later and sign in again

Temporary sessions expire. To return to the same account/profile:

```bash
aws login --profile aws-ai-lab
aws sts get-caller-identity --profile aws-ai-lab
```

Choose your existing project in the browser. Do not run sign-up again. Browser login supplies temporary credentials, so you do not need to manufacture an Access Key ID or Secret Access Key for this route. [1] [3]

### Step G - Stop safely

Remove resources created by a lab using that lab's cleanup checklist. Signing out does not delete resources or stop their charges. You can then end the local login session: [3]

```bash
aws logout --profile aws-ai-lab
```

## 5. If you use an advanced/conventional account instead

Use the advanced account sign-up guide [4]. Once activated, secure its root identity, configure an appropriate day-to-day non-root identity, and use the authentication path that identity supports. Do not create root access keys. [8]

- For an eligible IAM user/role using console-based local development, configure the documented `SignInLocalDevelopmentAccess` permission and use `aws login --profile aws-ai-lab`. This sign-in permission is not a substitute for permissions to use S3, Bedrock, or another service. [3]
- If you deliberately set up IAM Identity Center with an access portal, use `aws configure sso --profile aws-ai-lab`, followed by `aws sso login --profile aws-ai-lab`. The Start URL/issuer URL, SSO region, and account/role choices come from that actual Identity Center setup. An email address alone is not an SSO Start URL. [9]

Do not mix these routes or invent missing SSO values. For the beginner route in section 4, you do not have to configure SSO or manually paste permanent access keys first. [1]

## 6. Common problems

| What you see | What to do |
| --- | --- |
| `The config profile (aws-ai-lab) could not be found` | The local profile has not been created. Complete sign-up with `--profile aws-ai-lab`, or sign into your existing account using that named profile. |
| `Unable to locate credentials` | A profile name alone is not authentication. Finish browser authorization and retry the identity check. |
| `signup` is not recognized | Check the CLI version. Update CLI v2 or use the documented `aws login` fallback if the version supports it. |
| Asked for Access Key ID / Secret Access Key | You probably ran ordinary `aws configure`, which is not the browser-based path used here. Cancel without inventing values; use the appropriate sign-up/login route. |
| Expired login/session | Run `aws login --profile aws-ai-lab` and select the existing project. |
| Wrong or blank region | Read the region from the actual project, set it on this profile, then recheck. |
| `AccessDenied` | Confirm account, region, service support, and required permissions. Do not disable security controls or add broad permissions blindly. |
| A tutorial asks you to create root credentials, but your account uses projects/Builder ID | You are likely mixing advanced-account instructions with the new experience. Use the matching setup documentation. |

**Your immediate next action:** start week 1 offline. When ready for account setup, check `aws --version` and follow section 4. Do not start with `aws configure` access-key prompts.

## Sources

These sources support the account/authentication instructions, not a claim that the cloud labs were run. The original booklet contains the broader S3, AI, evaluation, and exam references. URLs are live documentation and may change after this guide's check date.

[1] https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html

[2] https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html

[3] https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html

[4] https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-creating.html

[5] https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html

[6] https://aws.amazon.com/free/free-tier-faqs

[7] https://docs.aws.amazon.com/accounts/latest/reference/register-mfa-devices.html

[8] https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html

[9] https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html

## Verification boundary

This guide and its planner/PDF can be checked offline. No AWS account was created or accessed, no sign-in initiated, no credentials read, no cloud API called, and no paid resources provisioned while producing this update. CLI command availability was checked through local help; authentication and cloud actions must be verified in your own account.
