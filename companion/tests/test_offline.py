"""Offline contract tests. All questions below are tiny non-exam fixtures."""
import builtins
import contextlib
import copy
import importlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def fixture():
    return [{"id": "fixture-1", "domain": "toy", "question": "Pick the letter A.",
             "options": {"A": "A", "B": "B"}, "answer": "A",
             "explanation": "A is the requested letter."}]


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.rag = importlib.import_module("offline_rag")

    def test_query_case_and_punctuation(self):
        self.assertEqual(self.rag.tokenize("  APPLE, apple! "), {"apple"})

    def test_retrieval_has_evidence_and_expected_source(self):
        hits = self.rag.retrieve("library books", k=1)
        self.assertEqual(hits[0]["id"], "TOY-01")
        self.assertIn("books", hits[0]["text"])
        self.assertGreater(hits[0]["score"], 0)

    def test_empty_unknown_and_nonpositive_k(self):
        for query in ("", "  !!! ", "xyzzy"):
            self.assertEqual(self.rag.retrieve(query), [])
        with self.assertRaises(ValueError):
            self.rag.retrieve("books", k=0)

    def test_recall_denominator_and_deduplication(self):
        self.assertEqual(self.rag.recall_at_k(["a", "a"], {"a", "b"}, 2), 0.5)
        self.assertEqual(self.rag.recall_at_k(["b", "a"], {"a"}, 1), 0)
        with self.assertRaises(ValueError):
            self.rag.recall_at_k([], set(), 1)
        with self.assertRaises(ValueError):
            self.rag.recall_at_k([], {"a"}, 0)

    def test_defined_evaluation_cases(self):
        report = self.rag.evaluate(k=2)
        self.assertEqual(len(report["cases"]), 4)
        self.assertEqual(report["mean_recall"], 1.0)
        self.assertTrue(all(case["retrieved"] for case in report["cases"]))


class QuizTests(unittest.TestCase):
    def setUp(self):
        self.quiz = importlib.import_module("quiz")

    def test_valid_list_and_wrapped_bank(self):
        self.assertEqual(self.quiz.validate_bank(fixture()), fixture())
        self.assertEqual(self.quiz.validate_bank({"questions": fixture()}), fixture())

    def test_invalid_fields_and_duplicate_ids(self):
        bad = [[], {}, "text", fixture() * 2]
        for field in ("id", "domain", "question", "options", "answer", "explanation"):
            item = fixture()
            del item[0][field]
            bad.append(item)
        for field, value in (("answer", "Z"), ("options", ["A", "B"]),
                             ("options", {"A": "A"}), ("explanation", " "),
                             ("options", {"A": "", "B": "B"}), ("id", True)):
            item = fixture()
            item[0][field] = value
            bad.append(item)
        for bank in bad:
            with self.subTest(bank=bank), self.assertRaises(ValueError):
                self.quiz.validate_bank(bank)

    def test_selection_filter_limit_seed_without_mutation(self):
        bank = fixture()
        for number in range(2, 8):
            question = copy.deepcopy(bank[0])
            question.update(id=f"fixture-{number}", domain="other")
            bank.append(question)
        original = copy.deepcopy(bank)
        first = self.quiz.select_questions(bank, domain="other", limit=2, seed=12)
        second = self.quiz.select_questions(bank, domain="other", limit=2, seed=12)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 2)
        self.assertTrue(all(q["domain"] == "other" for q in first))
        self.assertEqual(bank, original)
        self.assertEqual(self.quiz.select_questions(bank, domain="absent"), [])

    def test_check_and_interactive_explanations(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            path = Path(directory) / "bank.json"
            path.write_text(json.dumps(fixture()), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out), patch("builtins.input", side_effect=AssertionError("must not prompt")):
                self.assertEqual(self.quiz.main(["--bank", str(path), "--check"]), 0)
            out = io.StringIO()
            with contextlib.redirect_stdout(out), patch("builtins.input", side_effect=["invalid", "b"]):
                self.assertEqual(self.quiz.main(["--bank", str(path)]), 0)
            self.assertIn("A is the requested letter.", out.getvalue())
            self.assertIn("toy: 0/1", out.getvalue())

    def test_numeric_booklet_ids_and_domains_support_filtering(self):
        bank = fixture()
        bank[0].update(id=1, domain=3)
        original = copy.deepcopy(bank)
        validated = self.quiz.validate_bank(bank)
        self.assertEqual(validated[0]["id"], "1")
        self.assertEqual(len(self.quiz.select_questions(validated, domain="3")), 1)
        self.assertEqual(bank, original)

    def test_numeric_and_string_ids_cannot_hide_duplicate(self):
        bank = fixture()
        bank[0].update(id=1, domain=3)
        second = copy.deepcopy(bank[0])
        second["id"] = "1"
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            self.quiz.validate_bank([bank[0], second])

    def test_delivered_booklet_bank_loads_without_prompt(self):
        bank_path = ROOT.parent / "question-bank.json"
        self.assertTrue(bank_path.is_file(), "question bank must ship beside companion")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.quiz.main(["--bank", str(bank_path), "--check"]), 0)

    def test_missing_bank_is_controlled(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.quiz.main(["--bank", str(ROOT / "absent-bank.json"), "--check"]), 2)


class BedrockSafetyTests(unittest.TestCase):
    def run_blocking_boto(self, argv, env):
        real_import = builtins.__import__
        def guarded(name, *args, **kwargs):
            if name == "boto3" or name.startswith("botocore"):
                raise AssertionError("AWS SDK imported on a denied path")
            return real_import(name, *args, **kwargs)
        sys.modules.pop("bedrock_converse", None)
        with patch.dict(os.environ, env, clear=True), patch("builtins.__import__", side_effect=guarded):
            module = importlib.import_module("bedrock_converse")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return module.main(argv)

    def test_default_never_imports_sdk_even_with_model(self):
        self.assertEqual(self.run_blocking_boto([], {}), 0)
        self.assertEqual(self.run_blocking_boto([], {"BEDROCK_MODEL_ID": "synthetic-model"}), 0)

    def test_invoke_denied_without_model(self):
        self.assertEqual(self.run_blocking_boto(["--invoke"], {}), 2)
        self.assertEqual(self.run_blocking_boto(["--invoke"], {"BEDROCK_MODEL_ID": "  "}), 2)

    def test_missing_sdk_is_controlled(self):
        module = importlib.import_module("bedrock_converse")
        real_import = builtins.__import__
        def missing(name, *args, **kwargs):
            if name == "boto3":
                raise ImportError("fixture: boto3 absent")
            return real_import(name, *args, **kwargs)
        with patch.dict(os.environ, {"BEDROCK_MODEL_ID": "synthetic-model"}, clear=True), patch("builtins.__import__", side_effect=missing), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(module.main(["--invoke"]), 2)

    def test_converse_payload_and_error_redaction_without_network(self):
        module = importlib.import_module("bedrock_converse")
        from types import SimpleNamespace
        calls = []
        def converse(**kwargs):
            calls.append(kwargs)
            return {"output": {"message": {"content": [{"text": "Toy response."}]}},
                    "usage": {"inputTokens": 7, "outputTokens": 3}}
        def session(**kwargs):
            self.assertEqual(kwargs, {"profile_name": "aws-ai-lab", "region_name": "us-east-1"})
            return SimpleNamespace(client=client)
        def client(service, **kwargs):
            self.assertEqual(service, "bedrock-runtime")
            return SimpleNamespace(converse=converse)
        fake = SimpleNamespace(Session=session)
        with patch.dict(os.environ, {"BEDROCK_MODEL_ID": "synthetic-model"}, clear=True), patch.dict(sys.modules, {"boto3": fake, "botocore.config": SimpleNamespace(Config=lambda **kwargs: kwargs)}), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(module.main(["--invoke"]), 0)
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["modelId"], "synthetic-model")
        self.assertEqual(calls[0]["inferenceConfig"], {"maxTokens": 160})
        self.assertEqual(calls[0]["messages"][0]["role"], "user")
        self.assertIsInstance(calls[0]["messages"][0]["content"][0]["text"], str)
        fake.Session = lambda **kwargs: (_ for _ in ()).throw(RuntimeError("SECRET-FIXTURE"))
        err = io.StringIO()
        with patch.dict(os.environ, {"BEDROCK_MODEL_ID": "synthetic-model"}, clear=True), patch.dict(sys.modules, {"boto3": fake, "botocore.config": SimpleNamespace(Config=lambda **kwargs: kwargs)}), contextlib.redirect_stderr(err):
            self.assertEqual(module.main(["--invoke"]), 1)
        self.assertNotIn("SECRET-FIXTURE", err.getvalue())


if __name__ == "__main__":
    unittest.main()
