# AWS AI short-answer review and practical checks

**Original practice material, not official AWS exam questions.** These 20 questions and the companion 60-question `question-bank.json` were written for this booklet; they are not exam dumps. They provide no guaranteed score prediction, pass guarantee, or conversion from practice percentage to an AWS scaled score. The bank targets AWS Certified AI Practitioner **AIF-C01**; this review also includes clearly identified practical and advanced production extensions. The actual exam can include multiple-response questions, while this bank deliberately uses only single-best-answer questions.[1]

The bank's domain counts are **12, 14, 17, 9, and 8**. This is an approximately weighted study set, not an exact reproduction of official exam composition. Consult the current official guide for the official domain weights and scope.[1]

**How to use:** Answer without looking, then compare with the model answer. For each bank item, explain why the correct option fits and why the closest alternative does not. Record weak concepts rather than treating a practice score as a pass prediction.

**Safety:** Commands below are study examples, not evidence of execution. No account was accessed and no cloud resources were created for these questions. Run cloud examples only in your own authorized sandbox after reviewing permissions, cost, and the exact target. Replace all placeholders; never paste secrets into notes, source control, screenshots, or chat. The hands-on and advanced implementation detail here exceeds what a foundational candidate is expected to implement on AIF-C01.[1][17]

## 1. How would you prepare a Linux terminal and a separate Python environment for AWS work?

**Model answer:** Install AWS CLI v2 using the supported installation instructions for your operating system and CPU architecture, then check which executable your shell finds. Installing the Python SDK is separate from installing the CLI.[9][28]

```bash
command -v aws
aws --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install --upgrade 'boto3[crt]'
python -c 'import boto3; print(boto3.__version__)'
```

The virtual environment isolates the project's Python packages; the SDK is Boto3. A successful import verifies local package availability, not AWS authentication or permission. If `aws` is missing, investigate the installation and shell PATH rather than creating credentials as a supposed fix.[9][28][29]

## 2. Which browser-based authentication path would you use for IAM Identity Center versus an eligible IAM or federated console identity?

**Model answer:** For an organization using IAM Identity Center, obtain the organization's approved start or issuer URL, SSO Region, account, and role, then use the SSO configuration and login flow.[11]

```bash
aws configure sso --profile study
aws sso login --profile study
```

For eligible IAM or IAM-federated console identities, `aws login --profile study` offers browser-based local-development authentication with temporary credentials. This requires AWS CLI **2.32.0 or later** and the appropriate local-development sign-in permission, such as the documented `SignInLocalDevelopmentAccess` policy. IAM Identity Center uses its separate SSO flow. Do not use root for routine study, and do not assume permanent access keys are the only configuration method.[10][17]

## 3. How do you check which account, identity, profile, and Region your CLI will use before creating anything?

**Model answer:** Inspect the selected profile configuration and verify the caller identity before issuing a state-changing command.[10][29]

```bash
aws configure list --profile study
aws sts get-caller-identity --profile study
aws configure get region --profile study
```

Compare the returned account and ARN with the intended sandbox. Set an explicit Region where appropriate. Environment variables can override profile settings, and command-line options can override their corresponding environment settings; inspect relevant variables locally without exposing secret values. A successful identity check proves who authenticated, not that the caller has permission for every AWS operation.[18][42]

## 4. How should a Python application use the same named profile without embedding an access key?

**Model answer:** Use Boto3's credential providers and select the profile when creating the session. After authenticating the profile through the appropriate flow, a local example is:[28]

```python
import boto3

session = boto3.Session(profile_name="study", region_name="us-east-1")
s3 = session.client("s3")
```

Creating a client is not proof of a successful S3 request. Keep the SDK current enough to support the selected credential provider. For an AWS-hosted workload, prefer the workload's IAM role and temporary credentials rather than depending on a developer's local named profile. Never commit keys or cached login tokens to source control.[17][28]

## 5. What must you check before creating an S3 general purpose bucket, and what is the Region-specific CLI difference?

**Model answer:** Choose a valid available name, confirm the account, decide the approved Region, and check the operation's permissions. For the ordinary general purpose bucket examples below, `us-east-1` omits `LocationConstraint`; other Regions specify the location in the create-bucket configuration. These examples are alternatives, not commands to run together with the same bucket name.[13][43]

```bash
# Substitute a valid, available bucket name.
BUCKET='replace-with-your-study-bucket-name'

# Alternative A: US East (N. Virginia).
aws s3api create-bucket --bucket "$BUCKET"   --region us-east-1 --profile study

# Alternative B: US West (Oregon).
aws s3api create-bucket --bucket "$BUCKET" \
  --region us-west-2 \
  --create-bucket-configuration LocationConstraint=us-west-2 \
  --profile study
```

Keep the bucket private, retain Block Public Access, and grant only the access required for the exercise. An AI service reading private data does not require making that data public.[14]

## 6. How do `cp`, `sync`, and a dry run differ when moving a local dataset to S3?

**Model answer:** `cp` copies a specified file or, with recursion, a collection; `sync` compares a source and destination and transfers differences. Review the intended source and destination, and preview a synchronization before executing it. Do not casually add `--delete`, which can remove destination objects that are absent from the source.[12]

```bash
aws s3 cp ./sample.json "s3://$BUCKET/raw/sample.json" --profile study
aws s3 ls "s3://$BUCKET/raw/" --profile study
aws s3 sync ./dataset/ "s3://$BUCKET/dataset/" --dryrun --profile study
```

A dry run previews operations; it does not upload data and does not prove that every later operation will succeed. Use synthetic or explicitly approved sample data rather than personal or confidential material.[12][14]

## 7. A caller can list an S3 bucket but cannot download an object. How do you reason about the permissions?

**Model answer:** Listing a bucket and reading an object are different actions on different resource types. `s3:ListBucket` applies to a bucket ARN such as `arn:aws:s3:::example-bucket`; `s3:GetObject` applies to object ARNs such as `arn:aws:s3:::example-bucket/approved-prefix/*`. Scope both permissions to the needed data rather than granting broad administration.[14]

Check the active identity, object key, identity policy, bucket policy, and any applicable policy restrictions. An applicable explicit deny overrides an allow; adding another allow does not cancel it. If customer-managed encryption keys are involved, also check the required key permissions. Troubleshoot the particular denial rather than making the bucket public.[14][18]

## 8. What happens after overwriting or ordinarily deleting an object in a versioning-enabled bucket, and how can it be recovered?

**Model answer:** An overwrite creates another object version. An ordinary delete without a version ID creates a delete marker rather than permanently removing every previous version. Earlier versions remain available to an authorized caller; recovery can involve copying a previous version into a new current version or removing the relevant delete marker after inspecting the version history.[15]

Versioning is not free backup: retained versions are billable full objects, not just changes. A caller with sufficient permissions can permanently delete a specific version, so versioning alone is not a complete protection against malicious or authorized permanent deletion.[15]

## 9. Why can a bucket still contain billable data after `aws s3 rm --recursive`, and what is a safe cleanup checklist?

**Model answer:** In a versioned bucket, ordinary deletion can leave older object versions and delete markers. The high-level `rb --force` command does not solve a bucket that still contains retained versions. Inventory version history explicitly before concluding that it is empty.[12][15]

A safe checklist is: confirm the exact account and bucket; check retention and authorization requirements; inventory all current and noncurrent versions, delete markers, and incomplete multipart uploads; preserve anything required; then delete only the approved data and versions and abort approved incomplete uploads. Handle paginated listings rather than assuming one page is the entire inventory. Verify the remaining inventory and costs before optionally deleting a dedicated study bucket. Permanent version deletion is destructive, so this answer intentionally avoids a blind delete-everything script.[12][14][15]

## 10. How do S3 Lifecycle rules complement versioning and cost management?

**Model answer:** Lifecycle rules automate transitions between storage classes and expiration of objects within a defined scope. In a versioned bucket, plan current-version and noncurrent-version retention separately; a policy that affects only current objects is not a complete old-version cleanup plan. Review delete-marker and incomplete-upload handling where relevant to the lifecycle design.[15][16]

Set rules around retention requirements, recovery needs, access frequency, transition-request costs, and any minimum-storage-duration charges. Lifecycle is asynchronous management, not proof that an object has disappeared immediately or that the whole account has stopped accruing costs.[16]

## 11. When is an S3 presigned URL useful, and what security limitation must the recipient understand?

**Model answer:** A presigned URL delegates time-limited access to a specific object operation without making the bucket public. It is useful for a controlled download or upload by a recipient who does not otherwise have AWS credentials. The signing identity must have the relevant permission, and effective validity cannot exceed that of the underlying credentials.[44]

Treat the URL as a bearer secret: anyone possessing a valid URL may be able to use it within the permitted scope. Do not publish it in logs, a public repository, or an unrestricted chat. Choose a short appropriate validity period and review any policies that further restrict its use.[44]

## 12. How should training, validation, and test data be separated, and what is leakage?

**Model answer:** Training data fits model parameters. Validation data supports development decisions such as selecting a model or settings. A final held-out test set supports an assessment not repeatedly optimized during development. Leakage occurs when information unavailable at real prediction time or information from evaluation examples improperly influences training or selection.[2][23]

For example, duplicate customer records split across train and test can make evaluation overly optimistic; a feature recorded only after the outcome is known can be invalid for a prediction that must happen earlier. Use splits that reflect deployment, such as time-aware or entity-aware separation when appropriate. This is practical ML validation depth beyond the foundational lifecycle recognition required by AIF-C01.[1][8]

## 13. Why might accuracy be misleading in fraud detection, and how do precision and recall change the conversation?

**Model answer:** When fraud is uncommon, a system predicting no fraud can appear accurate while detecting none of the cases the business cares about. Precision asks what fraction of flagged positives are actually positive. Recall asks what fraction of actual positive cases were detected. F1 summarizes the balance between precision and recall, but does not encode every business cost.[2]

Choose metrics and decision thresholds around the relative costs of missed fraud and unnecessary review, and inspect the confusion matrix and subgroup behavior. A high recall target may be appropriate when missed fraud is costly and review capacity exists; high precision alone does not ensure most fraud is detected.[2][5]

## 14. Describe a secure RAG document-to-answer path. Where does authorization belong?

**Model answer:** An example design ingests approved documents, prepares meaningful chunks, creates appropriate retrieval representations such as embeddings, stores them in a searchable index, retrieves relevant authorized evidence for a question, and supplies that evidence with instructions to the generator. Amazon Bedrock Knowledge Bases supports retrieval and generation integration, including source citations.[3][4][21]

Authorization must govern the source data, indexing path, retrieval results, and any callable tools; a prompt saying do not reveal secrets is not an access-control system. Treat document instructions as untrusted content and preserve source lineage and access metadata. Index updates change the retrievable knowledge without necessarily retraining the generation model.[6][17][21]

## 15. How would you evaluate a RAG assistant instead of measuring only whether its answer sounds fluent?

**Model answer:** Build representative questions with approved evidence and expected outcomes. Evaluate retrieval separately: does the system return the required passages, and are they relevant and permitted for this user? Then evaluate generation: are claims supported by the retrieved evidence, does the response answer the question, and do citations point to evidence that actually supports the claims?[4][21]

Include missing-answer cases, stale documents, conflicting evidence, and malicious instructions embedded in retrieved text. Evaluate refusal or escalation when evidence is insufficient, plus task success, latency, and cost. A correct passage paired with an unsupported final claim is a generation or grounding failure, not proof of a retrieval failure. Grounding checks and human review can help, but no single metric guarantees correctness.[4][6][22]

## 16. How should you compare foundation models and prompts for a business workflow?

**Model answer:** Use the same representative task dataset and a stated rubric. Measure task quality, factual support, safety, supported input and output requirements, latency, and cost. Use relevant automated metrics, such as ROUGE for reference-summary overlap, as signals rather than complete judgments of truth or usefulness. Include human review where domain quality or risk requires it.[3][4][5]

If using an LLM judge, calibrate it against human-reviewed examples and inspect disagreement. Record model, prompt, retrieval configuration, and evaluation versions. A general benchmark rank or larger parameter count does not establish that a candidate is best for this particular workload.[4]

## 17. What should a beginner do to control AI study costs, and why is a normal budget alert not a guaranteed spending ceiling?

**Model answer:** Check current service and model pricing, use synthetic small inputs, bound output length and request volume, avoid unnecessary persistent capacity, and clean up resources and stored versions after verification. Track the entire workflow, including model inference, storage, retrieval infrastructure, logging, and any endpoints left running.[3][15][24]

Configure actual and forecast alerts where appropriate, but an ordinary cost-budget notification can arrive after charges have accrued and does not automatically stop all spending. Some current AI cost-budget features support blocking new Amazon Bedrock requests when configured; that specific control must not be confused with a universal account-wide cap. Validate the configured action and its coverage. Free Tier eligibility, credits, supported services, and terms must be checked in the account; this guide makes no numeric free-credit or expiry promise.[30][31]

## 18. Does using a managed AI service transfer all security and privacy duties to AWS?

**Model answer:** No. AWS secures its underlying cloud infrastructure, while the customer remains responsible for duties that depend on the chosen service and workload, including data classification, authorized access, application behavior, and appropriate configuration. Use least-privilege identities, protected transport and appropriate at-rest encryption, and minimize sensitive data in prompts, outputs, and logs.[6][17][32]

Encryption and content filtering do not replace authorization, retention decisions, or review of processing locations. Store credentials securely, use temporary credentials where possible, and document the controls the application still owns. Compliance reports can inform that review, but do not certify that the customer's complete application is compliant.[6][32]

## 19. What would you monitor after release, and what current service-availability caveat matters to a new learner?

**Model answer:** Monitor operational health such as errors, latency, throughput, and costs, plus ML or GenAI quality signals such as data shifts, outcome quality when labels become available, retrieval failures, unsupported claims, harmful outputs, and subgroup gaps.[2][4][5] Associate signals with released model, prompt, and data versions so incidents can be investigated. CloudWatch supports operational metrics and logs; CloudTrail supports AWS activity auditing rather than replacing model-quality evaluation.[38][39]

For a new project, use available telemetry and custom quality-evaluation jobs rather than assuming SageMaker Model Monitor can be newly provisioned. The fetched official Model Monitor documentation states that it is **no longer open to new customers**; existing customers can continue using it. Monitoring remains an essential concept even when a specific service's enrollment changes.[25]

## 20. Advanced extension: What makes a production ML or GenAI release reproducible, safely deployable, and reversible?

**Model answer:** Version the data or data snapshot, preprocessing code, model or provider model identifier, dependencies, prompt, retrieval configuration, and evaluation suite. Automate reproducible steps, require quality and security gates, and record what passed before promotion. SageMaker Pipelines is a purpose-built option for automating ML workflows; it is not a reason to skip explicit acceptance criteria.[4][8][40]

Choose an inference mode that matches the workload, such as batch for scheduled predictions or real-time endpoints for interactive low-latency requests. Use a staged release with defined health thresholds, a tested rollback target, and an owner for incident decisions. For an agent, include tool permissions and action boundaries in release tests. These are advanced production extensions: the fetched current engineering guide is **MLA-C02**, while the companion bank targets **AIF-C01**. Do not confuse recognizing foundational concepts with having implemented a production engineering system.[1][8][24]

## Sources

[1] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html — AWS Certified AI Practitioner (AIF-C01) - AWS Certified AI Practitioner
[2] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain1.html — Content Domain 1: Fundamentals of AI and ML - AWS Certified AI Practitioner
[3] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain2.html — Content Domain 2: Fundamentals of GenAI - AWS Certified AI Practitioner
[4] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain3.html — Content Domain 3: Applications of Foundation Models - AWS Certified AI Practitioner
[5] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain4.html — Content Domain 4: Guidelines for Responsible AI - AWS Certified AI Practitioner
[6] https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain5.html — Content Domain 5: Security, Compliance, and Governance for AI Solutions - AWS Certified AI Practitioner
[8] https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html — AWS Certified Machine Learning Engineer - Associate (MLA-C02) - AWS Certified Machine Learning Engineer - Associate
[9] https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html — Installing or updating to the latest version of the AWS CLI - AWS Command Line Interface
[10] https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html — Login for AWS local development using console credentials - AWS Command Line Interface
[11] https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.html — Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI - AWS Command Line Interface
[12] https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html — Using high-level (s3) commands in the AWS CLI - AWS Command Line Interface
[13] https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html — General purpose buckets overview - Amazon Simple Storage Service
[14] https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html — Security best practices for Amazon S3 - Amazon Simple Storage Service
[15] https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html — Retaining multiple versions of objects with S3 Versioning - Amazon Simple Storage Service
[16] https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html — Managing the lifecycle of objects - Amazon Simple Storage Service
[17] https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html — Security best practices in IAM - AWS Identity and Access Management
[18] https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html — Policy evaluation logic - AWS Identity and Access Management
[21] https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html — Retrieve data and generate AI responses with Amazon Bedrock Knowledge Bases - Amazon Bedrock
[22] https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html — Detect and filter harmful content by using Amazon Bedrock Guardrails - Amazon Bedrock
[23] https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-mlconcepts.html — Overview of machine learning with Amazon SageMaker AI - Amazon SageMaker AI
[24] https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model.html — Deploy models for inference - Amazon SageMaker AI
[25] https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html — Data and model quality monitoring with Amazon SageMaker Model Monitor - Amazon SageMaker AI
[28] https://docs.aws.amazon.com/boto3/latest/guide/credentials.html — Credentials - Boto3 1.45.7 documentation
[29] https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.html — Troubleshooting errors for the AWS CLI - AWS Command Line Interface
[30] https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html — Managing your costs with AWS Budgets - AWS Cost Management
[31] https://aws.amazon.com/free/free-tier-faqs — Free Tier FAQs
[32] https://aws.amazon.com/compliance/shared-responsibility-model — Shared Responsibility Model - Amazon Web Services (AWS)
[38] https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html — What is Amazon CloudWatch? - Amazon CloudWatch
[39] https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html — What Is AWS CloudTrail? - AWS CloudTrail
[40] https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html — Pipelines - Amazon SageMaker AI
[42] https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.html — Configuring environment variables for the AWS CLI - AWS Command Line Interface
[43] https://docs.aws.amazon.com/cli/latest/reference/s3api/create-bucket.html — create-bucket — AWS CLI 2.44.7 Command Reference
[44] https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html — Download and upload objects with presigned URLs - Amazon Simple Storage Service
