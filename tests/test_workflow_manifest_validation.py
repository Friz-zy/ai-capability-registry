"""Focused tests for workflow manifest loading and structural validation.

Covers the shared manifest contract for every registry-referenced workflow
manifest, the opt-in strict plain-scalar mode used for those manifests, and
the acceptance-criteria string contract that keeps external YAML parsers from
reading criteria as mappings.
"""

from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from registry_lib import RegistryError, load_registry, load_yaml


def load_validator_module():
    """Load the validator script without requiring it to be a package."""
    specification = importlib.util.spec_from_file_location(
        "validate_registry", ROOT / "scripts" / "validate-registry.py"
    )
    module = importlib.util.module_from_spec(specification)
    assert specification.loader is not None
    specification.loader.exec_module(module)
    return module


# A structurally complete manifest used as the base for mutation tests. The
# quoted acceptance criterion pins that quoted colon-space scalars stay
# strings under the strict plain-scalar mode.
VALID_MANIFEST_TEXT = """\
id: sample-workflow
name: Sample Workflow
description: Sample manifest for structural checks.
entry_conditions:
  - User requests a sample workflow run.
clarification_questions:
  - "What scope is agreed: plan-only or execution?"
stages:
  - id: discovery
    name: Discovery
    coordinator_goal: Understand the request.
    roles:
      - product-manager
    inputs:
      - user_request
    outputs:
      - sample_spec
    acceptance_criteria:
      - Scope is clear.
      - "Quoted criterion: colon-space remains a string."
    gate:
      type: approval_required
      by: coordinator
"""


def write_temp_manifest(directory: Path, content: str) -> Path:
    """Write manifest content into a temporary file and return its path."""
    manifest_path = directory / "workflow.yaml"
    manifest_path.write_text(content, encoding="utf-8")
    return manifest_path


class WorkflowManifestCorpusTests(unittest.TestCase):
    """Every registry-referenced manifest satisfies the shared contract."""

    def setUp(self):
        """Load the validator once per test."""
        self.validator = load_validator_module()
        self.workflows = load_registry("workflows")["workflows"]

    def test_registry_references_the_current_manifest_corpus(self):
        """The corpus size is pinned; update consciously when adding workflows."""
        self.assertEqual(35, len(self.workflows))

    def test_all_referenced_manifests_pass_strict_structural_validation(self):
        """Strict loading plus structural checks produce no errors for all manifests."""
        errors: list[str] = []
        self.validator.validate_workflow_manifests(self.workflows, errors)
        self.assertEqual([], errors)


class StrictPlainScalarModeTests(unittest.TestCase):
    """The strict plain-scalar mode guards description/goal-style regressions."""

    def test_strict_mode_rejects_unquoted_colon_space_in_mapping_value(self):
        """A plain mapping value containing ': ' fails strict loading."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(
                Path(directory),
                "id: sample-workflow\n"
                "name: Sample\n"
                "description: malformed value with: colon\n"
                "stages: []\n",
            )
            with self.assertRaises(RegistryError) as raised:
                load_yaml(manifest_path, reject_unquoted_colon_space=True)
            self.assertIn("unquoted ': '", str(raised.exception))

    def test_strict_mode_rejects_colon_space_in_list_item_mapping_value(self):
        """A plain list-item mapping value containing ': ' fails strict loading."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(
                Path(directory),
                "stages:\n"
                "  - name: Stage: with colon\n",
            )
            with self.assertRaises(RegistryError) as raised:
                load_yaml(manifest_path, reject_unquoted_colon_space=True)
            self.assertIn("unquoted ': '", str(raised.exception))

    def test_default_mode_still_parses_unquoted_colon_space(self):
        """Default parsing keeps the historical permissive semantics."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(
                Path(directory),
                "id: sample-workflow\n"
                "name: Sample\n"
                "description: malformed value with: colon\n"
                "stages: []\n",
            )
            manifest = load_yaml(manifest_path)
            self.assertEqual("malformed value with: colon", manifest["description"])

    def test_strict_mode_accepts_quoted_colon_scalar(self):
        """Quoted scalars containing ': ' load unchanged in strict mode."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(
                Path(directory),
                'id: sample-workflow\n'
                'name: Sample\n'
                'description: "quoted value: with colon"\n'
                'stages: []\n',
            )
            manifest = load_yaml(manifest_path, reject_unquoted_colon_space=True)
            self.assertEqual("quoted value: with colon", manifest["description"])

    def test_strict_mode_rejects_plain_sequence_item_under_acceptance_criteria(self):
        """The exact 'Plan-only scope: ...' sequence item fails strict loading."""
        content = VALID_MANIFEST_TEXT.replace(
            "      - Scope is clear.\n",
            "      - Plan-only scope: this stage is the terminal gate; no implementation_changes, test_results, or release artifacts are produced.\n",
        )
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), content)
            with self.assertRaises(RegistryError) as raised:
                load_yaml(manifest_path, reject_unquoted_colon_space=True)
            self.assertIn("unquoted ': '", str(raised.exception))

    def test_strict_mode_accepts_quoted_sequence_item_under_acceptance_criteria(self):
        """The same 'Plan-only scope: ...' wording quoted stays a valid string."""
        content = VALID_MANIFEST_TEXT.replace(
            "      - Scope is clear.\n",
            '      - "Plan-only scope: this stage is the terminal gate; no implementation_changes, test_results, or release artifacts are produced."\n',
        )
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), content)
            manifest = load_yaml(manifest_path, reject_unquoted_colon_space=True)
        self.assertEqual(
            "Plan-only scope: this stage is the terminal gate; no implementation_changes, test_results, or release artifacts are produced.",
            manifest["stages"][0]["acceptance_criteria"][0],
        )

    def test_strict_mode_rejects_plain_question_item_with_colon_space(self):
        """A plain 'What is the agreed scope: ...' question fails strict loading."""
        content = VALID_MANIFEST_TEXT.replace(
            '  - "What scope is agreed: plan-only or execution?"\n',
            "  - What is the agreed scope: plan-only or execution?\n",
        )
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), content)
            with self.assertRaises(RegistryError) as raised:
                load_yaml(manifest_path, reject_unquoted_colon_space=True)
            self.assertIn("unquoted ': '", str(raised.exception))

    def test_strict_mode_accepts_quoted_question_item(self):
        """The same question quoted stays a valid string in strict mode."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), VALID_MANIFEST_TEXT)
            manifest = load_yaml(manifest_path, reject_unquoted_colon_space=True)
        self.assertEqual(
            "What scope is agreed: plan-only or execution?",
            manifest["clarification_questions"][0],
        )
        # Valid block lists and quoted colon-containing items stay valid.
        self.assertEqual(
            ["User requests a sample workflow run."],
            manifest["entry_conditions"],
        )

    def test_default_mode_parses_plain_sequence_item_as_string(self):
        """Default parsing keeps the plain sequence item as a string."""
        content = VALID_MANIFEST_TEXT.replace(
            "      - Scope is clear.\n",
            "      - Plan-only scope: this stage is the terminal gate.\n",
        )
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), content)
            manifest = load_yaml(manifest_path)
        self.assertEqual(
            "Plan-only scope: this stage is the terminal gate.",
            manifest["stages"][0]["acceptance_criteria"][0],
        )

    def test_strict_mode_accepts_intentional_mappings_outside_acceptance_criteria(self):
        """Intentional mappings (stage entries, gates, routes) stay valid in strict mode."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), VALID_MANIFEST_TEXT)
            manifest = load_yaml(manifest_path, reject_unquoted_colon_space=True)
        stage = manifest["stages"][0]
        self.assertEqual("discovery", stage["id"])
        self.assertEqual({"type": "approval_required", "by": "coordinator"}, stage["gate"])

        # Rich authored manifests with many intentional mappings must also load.
        for relative_path in (
            "workflows/security-compliance/secure-sdd/workflow.yaml",
            "workflows/engineering/bugfix/workflow.yaml",
            "workflows/product-discovery/idea-validation/workflow.yaml",
        ):
            load_yaml(ROOT / relative_path, reject_unquoted_colon_space=True)


class WorkflowManifestStructureTests(unittest.TestCase):
    """The shared structural contract rejects malformed manifests."""

    def setUp(self):
        """Load the validator once per test."""
        self.validator = load_validator_module()

    def validate_content(self, content: str) -> list[str]:
        """Structurally validate manifest text written to a temporary file."""
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = write_temp_manifest(Path(directory), content)
            manifest = load_yaml(manifest_path, reject_unquoted_colon_space=True)
        errors: list[str] = []
        self.validator.validate_workflow_manifest(
            manifest,
            "sample-workflow",
            "workflows/sample/workflow.yaml",
            errors,
        )
        return errors

    def test_valid_manifest_passes(self):
        """A complete manifest produces no structural errors."""
        self.assertEqual([], self.validate_content(VALID_MANIFEST_TEXT))

    def test_mapping_valued_acceptance_criterion_is_rejected(self):
        """A criterion the subset parser reads as a mapping fails validation."""
        content = VALID_MANIFEST_TEXT.replace(
            "      - Scope is clear.\n",
            "      - auth: Bearer tokens for user endpoints\n",
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("acceptance_criteria must contain only strings" in error for error in errors),
            errors,
        )

    def test_mapping_valued_clarification_question_is_rejected(self):
        """A clarification question the subset parser reads as a mapping fails."""
        content = VALID_MANIFEST_TEXT.replace(
            '  - "What scope is agreed: plan-only or execution?"\n',
            "  - decision: go or no-go pivot research\n",
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("clarification_questions must contain only strings" in error for error in errors),
            errors,
        )

    def test_root_string_list_fields_reject_scalar_values(self):
        """Scalar root entry_conditions and clarification_questions fail validation."""
        content = VALID_MANIFEST_TEXT.replace(
            "entry_conditions:\n  - User requests a sample workflow run.\n",
            "entry_conditions: user asks for a sample run\n",
        ).replace(
            'clarification_questions:\n  - "What scope is agreed: plan-only or execution?"\n',
            "clarification_questions: what scope is agreed\n",
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("root entry_conditions must be a list" in error for error in errors),
            errors,
        )
        self.assertTrue(
            any("root clarification_questions must be a list" in error for error in errors),
            errors,
        )

    def test_root_string_list_fields_reject_null_values(self):
        """Bare/null root string-list keys fail the container-shape contract."""
        content = VALID_MANIFEST_TEXT.replace(
            "entry_conditions:\n  - User requests a sample workflow run.\n",
            "entry_conditions:\n",
        ).replace(
            'clarification_questions:\n  - "What scope is agreed: plan-only or execution?"\n',
            "clarification_questions:\n",
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("root entry_conditions must be a list" in error for error in errors),
            errors,
        )
        self.assertTrue(
            any("root clarification_questions must be a list" in error for error in errors),
            errors,
        )

    def test_stage_field_type_mismatch_is_rejected(self):
        """A scalar roles field fails the list contract."""
        content = VALID_MANIFEST_TEXT.replace(
            "    roles:\n      - product-manager\n",
            '    roles: product-manager\n',
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("roles must be a list" in error for error in errors),
            errors,
        )

    def test_root_id_must_match_registry_workflow_id(self):
        """A manifest whose root id differs from the registry id fails."""
        content = VALID_MANIFEST_TEXT.replace(
            "id: sample-workflow", "id: other-workflow", 1
        )
        errors = self.validate_content(content)
        self.assertTrue(
            any("root id must match the registry workflow id" in error for error in errors),
            errors,
        )


if __name__ == "__main__":
    unittest.main()
