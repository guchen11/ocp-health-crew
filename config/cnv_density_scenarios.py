"""
Snapshot / clone density scenarios for CNV-95003 A/B coverage.

- direct_snapshot_density (CNV-104705): PVC dataSource from VolumeSnapshot
- snapshot_clone_density (CNV-104702): DV source.snapshot (Purti path)
"""


def _density_variables(extra=None):
    """Shared vars for both density scenarios; extra merges/overrides."""
    variables = {
        "vmsPerNamespace": {
            "type": "int",
            "default": {"sanity": 2, "full": 20},
            "label": "VMs per Namespace",
            "min": 1,
            "max": 10000,
        },
        "namespaceCount": {
            "type": "int",
            "default": {"sanity": 1, "full": 1},
            "label": "Namespace Count",
            "min": 1,
            "max": 500,
        },
        "scaleMode": {
            "type": "choice",
            "default": {"sanity": "multi-node", "full": "multi-node"},
            "label": "Scale Mode",
            "choices": ["single-node", "multi-node"],
        },
        "targetNode": {
            "type": "str",
            "default": {"sanity": "", "full": ""},
            "label": "Target Node",
            "placeholder": "auto-select if empty (single-node only)",
        },
        "percentage_of_vms_to_validate": {
            "type": "int",
            "default": {"sanity": 100, "full": 25},
            "label": "VM Validation % (SSH)",
            "min": 0,
            "max": 100,
        },
        "max_ssh_retries": {
            "type": "int",
            "default": {"sanity": 8, "full": 16},
            "label": "Max SSH Retries",
            "min": 1,
            "max": 1000,
        },
        "vmMemory": {
            "type": "str",
            "default": {"sanity": "256Mi", "full": "256Mi"},
            "label": "VM Memory",
            "placeholder": "e.g. 256Mi, 512Mi",
        },
        "vmCpuRequest": {
            "type": "str",
            "default": {"sanity": "100m", "full": "100m"},
            "label": "CPU Request",
            "placeholder": "e.g. 100m (milliCPU)",
        },
        "vmCpuLimit": {
            "type": "str",
            "default": {"sanity": "1000m", "full": "1000m"},
            "label": "CPU Limit",
            "placeholder": "e.g. 1000m (milliCPU)",
        },
        "sourceStorageSize": {
            "type": "int",
            "default": {"sanity": 5120, "full": 5120},
            "label": "Source DV Size (MiB)",
            "min": 64,
            "max": 10240,
        },
        "vmStorageSize": {
            "type": "int",
            "default": {"sanity": 5120, "full": 5120},
            "label": "VM Disk Size (MiB)",
            "min": 64,
            "max": 10240,
        },
        "volumeSnapshotClassName": {
            "type": "str",
            "default": {
                "sanity": "ocs-storagecluster-rbdplugin-snapclass",
                "full": "ocs-storagecluster-rbdplugin-snapclass",
            },
            "label": "VolumeSnapshotClass",
            "placeholder": "e.g. ocs-storagecluster-rbdplugin-snapclass",
        },
        "imageUrl": {
            "type": "str",
            "default": {"sanity": "", "full": ""},
            "label": "VM Image URL",
            "placeholder": "default: Alpine 3.22 cloud image",
        },
        "qpsCreate": {
            "type": "int",
            "default": {"sanity": 10, "full": 10},
            "label": "Create QPS",
            "min": 1,
            "max": 200,
        },
        "burstCreate": {
            "type": "int",
            "default": {"sanity": 20, "full": 20},
            "label": "Create Burst",
            "min": 1,
            "max": 400,
        },
    }
    if extra:
        variables.update(extra)
    return variables


DENSITY_SCENARIOS = {
    "direct_snapshot_density": {
        "name": "Direct Snapshot Density",
        "icon": "📸",
        "description": (
            "Golden DV once, then VolumeSnapshot -> PVC dataSource -> VM "
            "(no CDI in the hot path). Tracks CNV-104705."
        ),
        "category": "Scale",
        "remote_name": "direct-snapshot-density",
        "default": False,
        "variables": _density_variables(),
    },
    "snapshot_clone_density": {
        "name": "Snapshot Clone Density",
        "icon": "💾",
        "description": (
            "Golden DV once, then VolumeSnapshot -> DV source.snapshot "
            "(Purti / CNV-95003 path). Optional cloneSource=pvc for A/B. "
            "Tracks CNV-104702."
        ),
        "category": "Scale",
        "remote_name": "snapshot-clone-density",
        "default": False,
        "variables": _density_variables(
            {
                "cloneSource": {
                    "type": "choice",
                    "default": {"sanity": "snapshot", "full": "snapshot"},
                    "label": "Clone Source",
                    "choices": ["snapshot", "pvc"],
                },
            }
        ),
    },
}
