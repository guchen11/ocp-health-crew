"""Tests for direct-snapshot-density HealthCrew templates (CNV-104705)."""

import unittest

from config.builtin_templates import BUILTIN_TEMPLATES
from config.cnv_scenarios import CNV_SCENARIOS


class DirectSnapshotDensityTemplateTests(unittest.TestCase):
    def setUp(self):
        self.scenario = CNV_SCENARIOS["direct_snapshot_density"]
        self.templates = {item["name"]: item for item in BUILTIN_TEMPLATES}

    def test_scenario_registration_matches_remote_runner(self):
        self.assertEqual("direct-snapshot-density", self.scenario["remote_name"])
        self.assertEqual("Scale", self.scenario["category"])
        self.assertFalse(self.scenario["default"])

    def test_scenario_defaults_match_cnv_scenario_vars(self):
        variables = self.scenario["variables"]
        self.assertEqual(
            {"sanity": 2, "full": 20},
            variables["vmsPerNamespace"]["default"],
        )
        self.assertEqual(
            {"sanity": 100, "full": 25},
            variables["percentage_of_vms_to_validate"]["default"],
        )
        self.assertEqual(
            {
                "sanity": "ocs-storagecluster-rbdplugin-snapclass",
                "full": "ocs-storagecluster-rbdplugin-snapclass",
            },
            variables["volumeSnapshotClassName"]["default"],
        )

    def test_sanity_template_targets_direct_snapshot_scenario(self):
        template = self.templates["Sanity - Direct Snapshot Density"]
        config = template["config"]
        self.assertTrue(template["name"].startswith("Sanity - "))
        self.assertEqual("sanity", config["scenario_mode"])
        self.assertEqual(["direct-snapshot-density"], config["scenario_tests"])
        self.assertEqual(
            "2",
            config["env_vars"]["direct_snapshot_density.vmsPerNamespace"],
        )
        self.assertEqual(
            "100",
            config["env_vars"][
                "direct_snapshot_density.percentage_of_vms_to_validate"
            ],
        )

    def test_full_template_targets_direct_snapshot_scenario(self):
        template = self.templates["Full - Direct Snapshot Density"]
        config = template["config"]
        self.assertEqual("full", config["scenario_mode"])
        self.assertEqual(["direct-snapshot-density"], config["scenario_tests"])
        self.assertEqual(
            "20",
            config["env_vars"]["direct_snapshot_density.vmsPerNamespace"],
        )
        self.assertEqual(
            "25",
            config["env_vars"][
                "direct_snapshot_density.percentage_of_vms_to_validate"
            ],
        )


if __name__ == "__main__":
    unittest.main()
