#!/usr/bin/env python3
"""Optional paid Bedrock Converse example. No AWS SDK or network by default."""
import argparse
import os
import sys

PROMPT = "In two short sentences, explain why a toy library labels its books. Use no personal data."


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--invoke", action="store_true", help="Explicitly allow an AWS call that may incur charges")
    args = parser.parse_args(argv)
    if not args.invoke:
        print("Safe default: no AWS SDK imported; no credentials loaded; no network call made.")
        print("Optional paid path: review account/model pricing and access first; use a least-privilege existing profile.")
        print("Set AWS_PROFILE (default aws-ai-lab), AWS_REGION (default us-east-1), and BEDROCK_MODEL_ID.")
        print("Then explicitly pass --invoke. The fixed public toy prompt requests at most 160 output tokens.")
        print("This cap is not a spending limit or cost guarantee. No cloud resources are provisioned.")
        return 0
    model_id = os.environ.get("BEDROCK_MODEL_ID", "").strip()
    if not model_id:
        print("Invocation refused: BEDROCK_MODEL_ID is required. No AWS SDK loaded or call made.", file=sys.stderr)
        return 2
    try:
        import boto3  # Deliberately inside the explicit opt-in path.
    except ImportError:
        print("Optional boto3 is missing. Install it inside a local virtual environment only.", file=sys.stderr)
        return 2
    try:
        # SDK profile credential providers, not embedded access keys. Existing profile only.
        session = boto3.Session(
            profile_name=os.environ.get("AWS_PROFILE") or "aws-ai-lab",
            region_name=os.environ.get("AWS_REGION") or "us-east-1",
        )
        from botocore.config import Config
        runtime = session.client("bedrock-runtime", config=Config(
            connect_timeout=5, read_timeout=30, retries={"total_max_attempts": 1},
        ))
        response = runtime.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": [{"text": PROMPT}]}],
            inferenceConfig={"maxTokens": 160},
        )
        print("Model output (untrusted; verify claims):")
        for block in response["output"]["message"]["content"]:
            if "text" in block:
                print(block["text"])
        usage = response.get("usage", {})
        print(f"Reported tokens: input={usage.get('inputTokens', 'unknown')}; "
              f"output={usage.get('outputTokens', 'unknown')}")
        return 0
    except Exception:
        # Do not echo exception text, credential objects, headers, or service response bodies.
        print("Bedrock call failed; details suppressed to avoid exposing credentials or account information. "
              "Check your existing profile/session, Region, model or inference-profile ID, Converse support, "
              "IAM permissions, and model access. A failed request is not a no-charge guarantee.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
