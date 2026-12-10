#!/usr/bin/env python3
"""Tests for tools/oldways.py. Standard library only.

    python3 -I -B tools/test_oldways.py

Each rule test copies the real registry to a temporary directory, breaks one
thing, and requires the checker to fail with a message naming that thing. A
check that cannot fail is not a check.
"""

import contextlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

_spec = importlib.util.spec_from_file_location("oldways", HERE / "oldways.py")
oldways = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(oldways)


def run(command, root):
    """Run one command against root. Return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = oldways.main([command, "--root", str(root)])
    return code, out.getvalue(), err.getvalue()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj):
    path.write_text(oldways.canonical(obj), encoding="utf-8")


class RegistryCase(unittest.TestCase):
    """Gives each test a private copy of the registry."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(
            ROOT,
            self.root,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
        )

    def some_case(self):
        return sorted((self.root / "cases").glob("*.json"))[0]

    def some_hypothesis(self):
        return sorted((self.root / "hypotheses").glob("*.json"))[0]

    def assert_fails(self, needle, command="check"):
        code, _, err = run(command, self.root)
        self.assertEqual(code, 1, msg=err)
        self.assertIn(needle, err)

    def add_audit_entry(self, audit_id):
        log = self.root / "verification" / "AUDIT_LOG.md"
        log.write_text(
            log.read_text(encoding="utf-8") + f"\n## {audit_id} — test entry\n",
            encoding="utf-8",
        )


class TheRealRegistry(unittest.TestCase):
    def test_passes(self):
        code, out, err = run("check", ROOT)
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.startswith("PASS "))

    def test_every_seed_case_is_recalled_or_audited(self):
        # The seed came from recall. Nothing may sit above 'recalled' without
        # an audit entry behind it.
        for path in sorted((ROOT / "cases").glob("*.json")):
            case = read_json(path)
            if case["evidence_status"] != "recalled":
                self.assertTrue(case.get("audit"), msg=path.name)

    def test_every_hypothesis_starts_n0_or_is_audited(self):
        for path in sorted((ROOT / "hypotheses").glob("*.json")):
            hyp = read_json(path)
            if hyp["novelty"] != "N0" or hyp["status"] != "untested":
                self.assertTrue(hyp.get("audit"), msg=path.name)


class Build(RegistryCase):
    def test_build_is_idempotent(self):
        code, out, _ = run("build", self.root)
        self.assertEqual((code, out), (0, "BUILD wrote 0 file(s)\n"))

    def test_fmt_is_idempotent(self):
        code, out, _ = run("fmt", self.root)
        self.assertEqual((code, out), (0, "FMT rewrote 0 file(s)\n"))

    def test_stale_index_is_caught_and_rebuilt(self):
        index = self.root / "INDEX.md"
        index.write_text(index.read_text(encoding="utf-8") + "stray line\n", encoding="utf-8")
        self.assert_fails("INDEX.md: generated content is stale")
        self.assertEqual(run("build", self.root)[0], 0)
        self.assertEqual(run("check", self.root)[0], 0)

    def test_edited_generated_block_is_caught(self):
        page = self.root / "threads" / "L1-hands" / "README.md"
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace("## Registered cases", "## Cases"), encoding="utf-8")
        self.assert_fails("threads/L1-hands/README.md: generated content is stale")

    def test_missing_marker_is_reported(self):
        page = self.root / "threads" / "L1-hands" / "README.md"
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace(oldways.END, ""), encoding="utf-8")
        self.assert_fails("needs exactly one generated-block marker pair")

    def test_stats_lists_empty_rows(self):
        code, out, _ = run("stats", self.root)
        self.assertEqual(code, 0)
        for region in oldways.load_repo(self.root)[0].enum("case", "region"):
            self.assertIn(f"`{region}`", out)


class RecordRules(RegistryCase):
    def test_duplicate_key(self):
        path = self.some_case()
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("{\n", '{\n  "id": "x",\n', 1), encoding="utf-8")
        self.assert_fails("duplicate key 'id'")

    def test_float_literal(self):
        path = self.some_case()
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace('"checked": false', '"checked": 0.5', 1), encoding="utf-8")
        self.assert_fails("float or non-finite literal")

    def test_carriage_return(self):
        path = self.some_case()
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assert_fails("contains a carriage return")

    def test_not_canonical(self):
        path = self.some_case()
        path.write_text(json.dumps(read_json(path)) + "\n", encoding="utf-8")
        self.assert_fails("not in canonical form")
        self.assertEqual(run("fmt", self.root)[0], 0)
        self.assertEqual(run("check", self.root)[0], 0)

    def test_unknown_field(self):
        path = self.some_case()
        case = read_json(path)
        case["verdict"] = "true"
        write_json(path, case)
        self.assert_fails("unknown field 'verdict'")

    def test_missing_field(self):
        path = self.some_case()
        case = read_json(path)
        del case["caveats"]
        write_json(path, case)
        self.assert_fails("missing required field 'caveats'")

    def test_bad_enum(self):
        path = self.some_case()
        case = read_json(path)
        case["evidence_status"] = "proven"
        write_json(path, case)
        self.assert_fails("'proven' is not one of")

    def test_id_must_match_file_name(self):
        path = self.some_case()
        case = read_json(path)
        case["id"] = "something-else"
        write_json(path, case)
        self.assert_fails("does not match the file name")

    def test_unknown_thread(self):
        path = self.some_case()
        case = read_json(path)
        case["threads"] = ["L9"]
        write_json(path, case)
        self.assert_fails("unknown thread L9")

    def test_stray_file_in_cases(self):
        (self.root / "cases" / "notes.txt").write_text("x\n", encoding="utf-8")
        self.assert_fails("cases/notes.txt: unexpected entry")


class EvidenceRules(RegistryCase):
    def edit_case(self, **changes):
        path = self.some_case()
        case = read_json(path)
        case.update(changes)
        write_json(path, case)
        return path, case

    def test_sourced_needs_a_checked_lead(self):
        self.edit_case(evidence_status="sourced")
        self.assert_fails("'sourced' needs a checked lead with a locator")

    def test_checked_lead_needs_a_locator(self):
        path, case = self.edit_case()
        case["leads"][0]["checked"] = True
        write_json(path, case)
        self.assert_fails("is checked but has no locator")

    def test_sourced_passes_with_a_located_lead(self):
        path, case = self.edit_case(evidence_status="sourced")
        case["leads"][0].update(checked=True, locator="p. 1")
        write_json(path, case)
        self.assertEqual(run("build", self.root)[0], 0)
        self.assertEqual(run("check", self.root)[0], 0)

    def test_verified_needs_two_leads_and_an_audit(self):
        path, case = self.edit_case(evidence_status="verified")
        case["leads"][0].update(checked=True, locator="p. 1")
        write_json(path, case)
        self.assert_fails("'verified' needs two checked leads")
        self.assert_fails("'verified' needs an audit entry")

    def test_verified_cannot_rest_on_popular_leads_alone(self):
        self.add_audit_entry("AUDIT-001")
        path, case = self.edit_case(evidence_status="verified", audit=["AUDIT-001"])
        case["leads"] = [
            {"cite": "a magazine", "kind": "popular", "checked": True, "locator": "p. 1"},
            {"cite": "a weblog", "kind": "popular", "checked": True, "locator": "para. 2"},
        ]
        write_json(path, case)
        self.assert_fails("'verified' needs a primary or scholarly checked lead")

    def test_retracted_needs_audit_and_reason(self):
        self.edit_case(evidence_status="retracted", caveats=[])
        self.assert_fails("'retracted' needs an audit entry")
        self.assert_fails("'retracted' needs a caveat saying why")

    def test_audit_id_must_exist_in_the_log(self):
        self.edit_case(audit=["AUDIT-999"])
        self.assert_fails("AUDIT-999 is not in verification/AUDIT_LOG.md")

    def test_correction_must_cite_this_cases_audit(self):
        self.add_audit_entry("AUDIT-001")
        self.edit_case(
            audit=["AUDIT-001"],
            corrections=[{"kind": "date", "was": "1795", "now": "1796", "audit": "AUDIT-002"}],
        )
        self.assert_fails("which is not in this case's audit list")

    def test_duplicate_audit_heading(self):
        self.add_audit_entry("AUDIT-001")
        self.add_audit_entry("AUDIT-001")
        self.assert_fails("AUDIT-001 appears twice")


class HypothesisRules(RegistryCase):
    def edit_hypothesis(self, **changes):
        path = self.some_hypothesis()
        hyp = read_json(path)
        hyp.update(changes)
        write_json(path, hyp)

    def test_status_change_needs_audit(self):
        self.edit_hypothesis(status="supported")
        self.assert_fails("status 'supported' needs an audit entry")

    def test_preregistration_needs_audit(self):
        self.edit_hypothesis(status="preregistered")
        self.assert_fails("status 'preregistered' needs an audit entry")

    def test_novelty_above_n0_needs_audit(self):
        self.edit_hypothesis(novelty="N2")
        self.assert_fails("novelty N2 needs an audit entry")

    def test_unknown_case_reference(self):
        self.edit_hypothesis(cases=["no-such-case"])
        self.assert_fails("unknown case 'no-such-case'")

    def test_id_must_carry_its_thread(self):
        self.edit_hypothesis(thread="P6")
        self.assert_fails("id does not carry its thread P6")


class ThreadRules(RegistryCase):
    def test_thread_needs_a_counter_case(self):
        # Turn every non-supporting primary case of P2 into a supporting one.
        for path in sorted((self.root / "cases").glob("*.json")):
            case = read_json(path)
            if case["threads"][0] == "P2" and case["role"] != "supports":
                case["role"] = "supports"
                write_json(path, case)
        self.assert_fails("thread P2: no primary case with role cuts_against or ambiguous")

    def test_thread_needs_a_hypothesis(self):
        for path in sorted((self.root / "hypotheses").glob("H-L2-*.json")):
            path.unlink()
        self.assert_fails("thread L2: no hypothesis")

    def test_thread_needs_a_page(self):
        (self.root / "threads" / "L1-hands" / "README.md").unlink()
        self.assert_fails("threads/L1-hands/README.md: missing thread page")

    def test_unlisted_thread_directory(self):
        (self.root / "threads" / "X9-extra").mkdir()
        self.assert_fails("threads/X9-extra/: directory is not in threads/threads.json")


class Validator(unittest.TestCase):
    def errors(self, value, schema):
        found = []
        oldways.validate(value, schema, "x", found)
        return found

    def test_fails_closed_on_unknown_keyword(self):
        with self.assertRaises(oldways.RegistryError):
            self.errors("a", {"type": "string", "maxLength": 3})

    def test_fails_closed_on_unknown_type(self):
        with self.assertRaises(oldways.RegistryError):
            self.errors(1, {"type": "number"})

    def test_type_mismatch(self):
        self.assertEqual(self.errors(1, {"type": "string"}), ["x: expected string"])

    def test_pattern_and_whitespace(self):
        self.assertTrue(self.errors("Bad Id", {"type": "string", "pattern": "^[a-z-]+$"}))
        self.assertTrue(self.errors(" padded ", {"type": "string"}))
        self.assertEqual(self.errors("good-id", {"type": "string", "pattern": "^[a-z-]+$"}), [])

    def test_unique_items(self):
        schema = {"type": "array", "uniqueItems": True}
        self.assertTrue(self.errors(["a", "a"], schema))
        self.assertEqual(self.errors(["a", "b"], schema), [])

    def test_true_is_not_the_string_true(self):
        self.assertTrue(self.errors("true", {"type": "boolean"}))


class Rendering(unittest.TestCase):
    def test_table_cells_escape_pipes(self):
        self.assertIn("a \\| b", oldways._table(["h"], [["a | b"]]))

    def test_share_rounds_half_up_without_floats(self):
        self.assertEqual(oldways._share(1, 8), "1 (13%)")
        self.assertEqual(oldways._share(1, 3), "1 (33%)")
        self.assertEqual(oldways._share(0, 0), "0")

    def test_splice_rejects_reversed_markers(self):
        text = f"head\n{oldways.END}\n{oldways.BEGIN}\n"
        with self.assertRaises(oldways.RegistryError):
            oldways.splice_thread_page(text, "block", "page")


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])
