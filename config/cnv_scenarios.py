"""
CNV Scenarios Configuration

Defines the available kube-burner test scenarios for the HealthCrew dashboard.
Each scenario maps to a test name understood by run-workloads.sh in the
cnv-scenarios repository.

Variables are env-var overrides passed to run-workloads.sh.  Names are
case-sensitive and must match the YAML vars files exactly.

Variables are split into:
  - CNV_GLOBAL_VARIABLES: apply to any/all scenarios
  - per-scenario "variables": unique to that test
"""

# ─── Global variables (shared across most/all scenarios) ─────────────────────
CNV_GLOBAL_VARIABLES = {
    "storageClassName": {
        "type": "str", "label": "Storage Class",
        "icon": "💿",
        "default": {"sanity": "", "full": ""},
        "placeholder": {"sanity": "default: ocs-storagecluster-ceph-rbd-virtualization", "full": "default: ocs-storagecluster-ceph-rbd-virtualization"},
    },
    "nodeSelector": {
        "type": "str", "label": "Node Selector",
        "icon": "🎯",
        "default": {"sanity": "", "full": ""},
        "placeholder": {"sanity": "e.g. node-role.kubernetes.io/worker=", "full": "e.g. node-role.kubernetes.io/worker="},
    },
    "maxWaitTimeout": {
        "type": "str", "label": "Max Wait Timeout",
        "icon": "⏱️",
        "default": {"sanity": "5m", "full": "30m"},
        "placeholder": {"sanity": "Sanity default: 5m", "full": "Full default: 30m"},
    },
    "jobPause": {
        "type": "str", "label": "Job Pause",
        "icon": "⏸️",
        "default": {"sanity": "10s", "full": "2m"},
        "placeholder": {"sanity": "Sanity default: 10s", "full": "Full default: 2m"},
    },
    "cleanup": {
        "type": "bool", "label": "Cleanup After Test",
        "icon": "🧹",
        "default": {"sanity": True, "full": True},
        "placeholder": {"sanity": "", "full": ""},
    },
    "esServer": {
        "type": "str", "label": "Elasticsearch Server",
        "icon": "🔍",
        "default": {"sanity": "", "full": ""},
        "suggested": "http://f01-h08-000-1029u.rdu2.scalelab.redhat.com:9200",
        "placeholder": {"sanity": "ES URL (enables metadata/validation indexing)", "full": "ES URL (enables metadata/validation indexing)"},
    },
}


CNV_SCENARIOS = {
    # ─── Resource Limits ─────────────────────────────────────────────────
    "cpu_limits": {
        "name": "CPU Limits",
        "icon": "🔥",
        "description": "Test CPU core allocations per VM with OS-level verification (nproc + stress-ng)",
        "category": "Resource Limits",
        "remote_name": "cpu-limits",
        "default": True,
        "variables": {
            "cpuCores": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "CPU Cores", "min": 1, "max": 128},
            "cpuSockets": {"type": "int", "default": {"sanity": 1, "full": 512}, "label": "CPU Sockets", "min": 1, "max": 1024},
            "cpuMaxSockets": {"type": "int", "default": {"sanity": 1, "full": 512}, "label": "CPU maxSockets", "min": 1, "max": 1024},
            "bootloaderEfi": {"type": "bool", "default": {"sanity": True, "full": False}, "label": "Bootloader EFI"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 50},
            "memory": {"type": "str", "default": {"sanity": "512Mi", "full": "8Gi"}, "label": "Memory per VM", "placeholder": "e.g. 2Gi, 8Gi"},
            "storage": {"type": "str", "default": {"sanity": "10Gi", "full": "10Gi"}, "label": "Storage Size", "placeholder": "e.g. 10Gi, 50Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
        },
    },
    "memory_limits": {
        "name": "Memory Limits",
        "icon": "💾",
        "description": "Test memory allocations per VM with OS-level verification (free -m + stress-ng)",
        "category": "Resource Limits",
        "remote_name": "memory-limits",
        "default": True,
        "variables": {
            "memorySize": {"type": "str", "default": {"sanity": "2Gi", "full": "350Gi"}, "label": "Memory Size", "placeholder": "e.g. 4Gi, 64Gi, 450Gi"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 50},
            "cpuCores": {"type": "int", "default": {"sanity": 4, "full": 16}, "label": "CPU Cores", "min": 1, "max": 128},
            "storage": {"type": "str", "default": {"sanity": "20Gi", "full": "50Gi"}, "label": "Storage Size", "placeholder": "e.g. 20Gi, 50Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
        },
    },
    "disk_limits": {
        "name": "Disk Limits",
        "icon": "💿",
        "description": "Test disk count and sizes per VM with OS-level verification (lsblk)",
        "category": "Resource Limits",
        "remote_name": "disk-limits",
        "default": True,
        "variables": {
            "diskCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "Disk Count", "min": 1, "max": 256},
            "diskSize": {"type": "str", "default": {"sanity": "10Gi", "full": "100Ti"}, "label": "Disk Size", "placeholder": "e.g. 10Gi, 100Gi, 100Ti"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 50},
            "cpuCores": {"type": "int", "default": {"sanity": 4, "full": 16}, "label": "CPU Cores", "min": 1, "max": 128},
            "memory": {"type": "str", "default": {"sanity": "8Gi", "full": "32Gi"}, "label": "Memory per VM", "placeholder": "e.g. 32Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
            "diskBus": {"type": "choice", "default": {"sanity": "scsi", "full": "scsi"}, "label": "Disk Bus", "choices": ["virtio", "scsi"]},
        },
    },

    # ─── Hot-plug ────────────────────────────────────────────────────────
    "disk_hotplug": {
        "name": "Disk Hot-plug",
        "icon": "🔌",
        # KubeVirt max volumes/disks is 256 total; rootdisk + cloudinit leave 254 hotplug slots.
        "description": "Test hot-plugging up to 254 disks per VM with automated mounting and OS validation",
        "category": "Hot-plug",
        "remote_name": "disk-hotplug",
        "default": True,
        "variables": {
            "diskCount": {"type": "int", "default": {"sanity": 15, "full": 254}, "label": "Disk Count", "min": 1, "max": 254},
            "pvcSize": {"type": "str", "default": {"sanity": "2Gi", "full": "1Gi"}, "label": "PVC Size", "placeholder": "e.g. 1Gi, 5Gi"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 10},
            "cpuCores": {"type": "int", "default": {"sanity": 2, "full": 16}, "label": "CPU Cores", "min": 1, "max": 32},
            "memory": {"type": "str", "default": {"sanity": "4Gi", "full": "32Gi"}, "label": "Memory per VM", "placeholder": "e.g. 4Gi"},
            "storage": {"type": "str", "default": {"sanity": "20Gi", "full": "20Gi"}, "label": "Root Disk Size", "placeholder": "e.g. 20Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
            "validateHotplugFromOs": {"type": "bool", "default": {"sanity": True, "full": True}, "label": "Validate from OS (SSH)"},
            "validatePvcBySize": {"type": "bool", "default": {"sanity": True, "full": True}, "label": "Validate PVC sizes"},
            "hotplugPersist": {"type": "bool", "default": {"sanity": True, "full": True}, "label": "Persist hot-plugged volumes"},
            "hotplugTimeout": {"type": "str", "default": {"sanity": "15m", "full": "30m"}, "label": "Hot-plug Timeout", "placeholder": "e.g. 15m, 30m"},
        },
    },
    "nic_hotplug": {
        "name": "NIC Hot-plug",
        "icon": "🌐",
        "description": "Test adding up to 28 network interfaces per VM (simple bridge + VLAN bridge)",
        "category": "Hot-plug",
        "remote_name": "nic-hotplug",
        "default": True,
        "variables": {
            "nicCount": {"type": "int", "default": {"sanity": 5, "full": 28}, "label": "NIC Count", "min": 1, "max": 28},
            "baseInterface": {"type": "str", "default": {"sanity": "", "full": ""}, "label": "Base Interface", "placeholder": "auto-detect if empty (e.g. ens2f0)"},
            "cleanupNncp": {"type": "bool", "default": {"sanity": True, "full": True}, "label": "Cleanup NNCPs after test"},
            "cpuCores": {"type": "int", "default": {"sanity": 4, "full": 16}, "label": "CPU Cores", "min": 1, "max": 64},
            "memory": {"type": "str", "default": {"sanity": "8Gi", "full": "64Gi"}, "label": "Memory per VM", "placeholder": "e.g. 16Gi"},
            "storage": {"type": "str", "default": {"sanity": "50Gi", "full": "50Gi"}, "label": "Storage Size", "placeholder": "e.g. 50Gi"},
        },
    },

    # ─── Performance ─────────────────────────────────────────────────────
    "high_memory": {
        "name": "High Memory",
        "icon": "📈",
        "description": "Test performance with high memory allocation and guest OS validation",
        "category": "Performance",
        "remote_name": "high-memory",
        "default": True,
        "variables": {
            "highMemory": {"type": "str", "default": {"sanity": "64Gi", "full": "350Gi"}, "label": "Memory Size", "placeholder": "e.g. 64Gi, 256Gi, 450Gi"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 10},
            "cpuCores": {"type": "int", "default": {"sanity": 4, "full": 16}, "label": "CPU Cores", "min": 1, "max": 128},
            "storage": {"type": "str", "default": {"sanity": "50Gi", "full": "50Gi"}, "label": "Storage Size", "placeholder": "e.g. 50Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
            "enablePerfTest": {"type": "bool", "default": {"sanity": False, "full": True}, "label": "Enable perf test in VM"},
        },
    },
    "large_disk": {
        "name": "Large Disk",
        "icon": "🗄️",
        "description": "Test performance with very large disks and guest OS size validation",
        "category": "Performance",
        "remote_name": "large-disk",
        "default": True,
        "variables": {
            "largeDiskSize": {"type": "str", "default": {"sanity": "100Gi", "full": "100Ti"}, "label": "Large Disk Size", "placeholder": "e.g. 500Gi, 1Ti, 100Ti"},
            "rootStorage": {"type": "str", "default": {"sanity": "50Gi", "full": "50Gi"}, "label": "Root Storage", "placeholder": "e.g. 50Gi"},
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 10},
            "cpuCores": {"type": "int", "default": {"sanity": 4, "full": 16}, "label": "CPU Cores", "min": 1, "max": 128},
            "memory": {"type": "str", "default": {"sanity": "16Gi", "full": "32Gi"}, "label": "Memory per VM", "placeholder": "e.g. 32Gi"},
            "volumeMode": {"type": "choice", "default": {"sanity": "Block", "full": "Block"}, "label": "Volume Mode", "choices": ["Block", "Filesystem"]},
            "enablePerfTest": {"type": "bool", "default": {"sanity": False, "full": True}, "label": "Enable perf test in VM"},
        },
    },
    "minimal_resources": {
        "name": "Minimal Resources",
        "icon": "🪶",
        "description": "Test with minimal resource allocation using CirrOS VMs and password-based SSH",
        "category": "Performance",
        "remote_name": "minimal-resources",
        "default": True,
        "variables": {
            "vmCount": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "VM Count", "min": 1, "max": 50},
            "minCpu": {"type": "str", "default": {"sanity": "500m", "full": "100m"}, "label": "Min CPU", "placeholder": "e.g. 100m, 250m (milliCPU)"},
            "minMemory": {"type": "str", "default": {"sanity": "512Mi", "full": "256Mi"}, "label": "Min Memory", "placeholder": "e.g. 64Mi, 128Mi, 256Mi"},
            "minStorage": {"type": "str", "default": {"sanity": "1Gi", "full": "256Mi"}, "label": "Min Storage", "placeholder": "e.g. 100Mi, 256Mi"},
        },
    },

    # ─── Scale ───────────────────────────────────────────────────────────
    "per_host_density": {
        "name": "Per-Host Density",
        "icon": "📊",
        "description": "Test VM density with single-node or multi-node distribution, multiple namespaces",
        "category": "Scale",
        "remote_name": "per-host-density",
        "default": False,
        "variables": {
            "vmsPerNamespace": {"type": "int", "default": {"sanity": 15, "full": 500}, "label": "VMs per Namespace", "min": 1, "max": 10000},
            "namespaceCount": {"type": "int", "default": {"sanity": 2, "full": 20}, "label": "Namespace Count", "min": 1, "max": 500},
            "scaleMode": {"type": "choice", "default": {"sanity": "multi-node", "full": "multi-node"}, "label": "Scale Mode", "choices": ["single-node", "multi-node"]},
            "targetNode": {"type": "str", "default": {"sanity": "", "full": ""}, "label": "Target Node", "placeholder": "auto-select if empty (single-node only)"},
            "percentage_of_vms_to_validate": {"type": "int", "default": {"sanity": 50, "full": 10}, "label": "VM Validation % (SSH)", "min": 0, "max": 100},
            "max_ssh_retries": {"type": "int", "default": {"sanity": 60, "full": 240}, "label": "Max SSH Retries", "min": 1, "max": 1000},
            "vmMemory": {"type": "str", "default": {"sanity": "256Mi", "full": "256Mi"}, "label": "VM Memory", "placeholder": "e.g. 256Mi, 512Mi"},
            "vmCpuCores": {"type": "int", "default": {"sanity": 100, "full": 100}, "label": "VM CPU (milliCPU)", "min": 50, "max": 16000},
            "vmCpuRequest": {"type": "str", "default": {"sanity": "100m", "full": "100m"}, "label": "CPU Request", "placeholder": "e.g. 100m (milliCPU)"},
            "vmCpuLimit": {"type": "str", "default": {"sanity": "1000m", "full": "1000m"}, "label": "CPU Limit", "placeholder": "e.g. 1000m (milliCPU)"},
            "sourceStorageSize": {"type": "int", "default": {"sanity": 256, "full": 256}, "label": "Source DV Size (MiB)", "min": 64, "max": 10240},
            "vmStorageSize": {"type": "int", "default": {"sanity": 256, "full": 256}, "label": "VM Disk Size (MiB)", "min": 64, "max": 10240},
            "imageUrl": {"type": "str", "default": {"sanity": "", "full": ""}, "label": "VM Image URL", "placeholder": "default: Alpine 3.22 cloud image"},
            "shutdownBatchSize": {"type": "int", "default": {"sanity": 50, "full": 50}, "label": "Shutdown Batch Size", "min": 1, "max": 500},
            "jobIterationDelay": {"type": "str", "default": {"sanity": "2s", "full": "2s"}, "label": "Iteration Delay", "placeholder": "e.g. 2s, 5s (delay between namespaces)"},
            "sleepBetweenPhases": {"type": "str", "default": {"sanity": "1m", "full": "2m"}, "label": "Sleep Between Phases", "placeholder": "e.g. 2m, 5m"},
            "skipVmShutdown": {"type": "bool", "default": {"sanity": False, "full": False}, "label": "Skip VM Shutdown phase"},
            "skipVmRestart": {"type": "bool", "default": {"sanity": False, "full": False}, "label": "Skip VM Restart phase"},
            "qpsCreate": {"type": "int", "default": {"sanity": 20, "full": 20}, "label": "Create QPS", "min": 1, "max": 200},
            "burstCreate": {"type": "int", "default": {"sanity": 40, "full": 40}, "label": "Create Burst", "min": 1, "max": 400},
            "qpsShutdown": {"type": "int", "default": {"sanity": 10, "full": 10}, "label": "Shutdown QPS", "min": 1, "max": 200},
            "burstShutdown": {"type": "int", "default": {"sanity": 20, "full": 20}, "label": "Shutdown Burst", "min": 1, "max": 400},
            "qpsStartup": {"type": "int", "default": {"sanity": 30, "full": 30}, "label": "Startup QPS", "min": 1, "max": 200},
            "burstStartup": {"type": "int", "default": {"sanity": 60, "full": 60}, "label": "Startup Burst", "min": 1, "max": 400},
        },
    },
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
        "variables": {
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
        },
    },
    "requested_ip_udn": {
        "name": "Requested IP on Primary UDN",
        "icon": "🌐",
        "description": "Assign requested IP addresses to VMs on a primary UserDefinedNetwork and validate VMI, IPAM, and guest state",
        "category": "Scale",
        "remote_name": "requested-ip-udn",
        "default": False,
        "variables": {
            "vmCount": {"type": "int", "default": {"sanity": 2, "full": 100}, "label": "VM Count", "min": 1, "max": 1000},
            "udnName": {"type": "str", "default": {"sanity": "scale-test-udn", "full": "scale-test-udn"}, "label": "UDN Name"},
            "udnSubnet": {"type": "str", "default": {"sanity": "172.16.0.0/16", "full": "172.16.0.0/16"}, "label": "UDN Subnet", "placeholder": "e.g. 172.16.0.0/16"},
            "subnetPrefix": {"type": "str", "default": {"sanity": "172.16.0", "full": "172.16.0"}, "label": "Requested IP Prefix", "placeholder": "e.g. 172.16.0"},
            "ipOffset": {"type": "int", "default": {"sanity": 2, "full": 2}, "label": "First IP Offset", "min": 1, "max": 254},
            "memory": {"type": "str", "default": {"sanity": "256Mi", "full": "256Mi"}, "label": "Memory per VM", "placeholder": "e.g. 256Mi, 512Mi"},
            "validateSSH": {"type": "bool", "default": {"sanity": True, "full": True}, "label": "Validate Guest IP over SSH"},
            "sshSamplePercent": {"type": "int", "default": {"sanity": 100, "full": 25}, "label": "Guest IP Validation %", "min": 0, "max": 100},
            "maxSshRetries": {"type": "int", "default": {"sanity": 10, "full": 10}, "label": "Max SSH Retries", "min": 1, "max": 1000},
            "sshRetryDelaySeconds": {"type": "int", "default": {"sanity": 5, "full": 5}, "label": "SSH Retry Delay (seconds)", "min": 0, "max": 300},
            "udnPause": {"type": "str", "default": {"sanity": "15s", "full": "15s"}, "label": "UDN Ready Pause", "placeholder": "e.g. 15s, 30s"},
        },
    },
    "virt_capacity_benchmark": {
        "name": "Virt Capacity Benchmark",
        "icon": "🏋️",
        "description": "Comprehensive capacity testing with volume resize, restart, snapshot, and migration",
        "category": "Scale",
        "remote_name": "virt-capacity-benchmark",
        "default": False,
        "variables": {
            "vmCount": {"type": "int", "default": {"sanity": 5, "full": 20}, "label": "VM Count", "min": 1, "max": 100},
            "rootVolumeSize": {"type": "int", "default": {"sanity": 20, "full": 20}, "label": "Root Volume (GiB)", "min": 5, "max": 500},
            "dataVolumeSize": {"type": "int", "default": {"sanity": 10, "full": 10}, "label": "Data Volume (GiB)", "min": 1, "max": 500},
            "volumeSizeIncrement": {"type": "int", "default": {"sanity": 5, "full": 5}, "label": "Volume Resize Increment (GiB)", "min": 1, "max": 100},
            "skipResizeJob": {"type": "bool", "default": {"sanity": True, "full": False}, "label": "Skip Resize Job"},
            "skipMigrationJob": {"type": "bool", "default": {"sanity": True, "full": False}, "label": "Skip Migration Job"},
            "percentage_of_vms_to_validate": {"type": "int", "default": {"sanity": 25, "full": 50}, "label": "VM Validation % (SSH)", "min": 0, "max": 100},
            "max_ssh_retries": {"type": "int", "default": {"sanity": 8, "full": 30}, "label": "Max SSH Retries", "min": 1, "max": 100},
        },
    },
    # ─── HCP (Hosted Control Planes) ────────────────────────────────────
    "hcp_scale": {
        "name": "HCP Scale",
        "icon": "☁️",
        "description": "Create hosted clusters with kubevirt workers, validate all VMs running",
        "category": "HCP",
        "remote_name": "hcp-scale",
        "default": False,
        "custom_script": "hcp-scale-test.sh",
        "variables": {
            "clusterCount": {"type": "int", "default": {"sanity": 1, "full": 3}, "label": "Cluster Count", "min": 1, "max": 10},
            "workersPerCluster": {"type": "int", "default": {"sanity": 5, "full": 200}, "label": "Workers per Cluster", "min": 1, "max": 500},
            "workerCpu": {"type": "int", "default": {"sanity": 1, "full": 1}, "label": "Worker CPU Cores", "min": 1, "max": 16},
            "workerMemory": {"type": "str", "default": {"sanity": "4Gi", "full": "4Gi"}, "label": "Worker Memory", "placeholder": "e.g. 4Gi, 8Gi"},
            "workerRootVolume": {"type": "int", "default": {"sanity": 16, "full": 16}, "label": "Worker Root Volume (GiB)", "min": 10, "max": 200},
            "releaseImage": {"type": "str", "default": {"sanity": "quay.io/openshift-release-dev/ocp-release:4.19.3-multi", "full": "quay.io/openshift-release-dev/ocp-release:4.19.3-multi"}, "label": "Release Image", "placeholder": "quay.io/openshift-release-dev/ocp-release:X.Y.Z-multi"},
            "etcdStorageClass": {"type": "str", "default": {"sanity": "lvms-lvmetcd", "full": "lvms-lvmetcd"}, "label": "etcd Storage Class"},
            "pullSecretPath": {"type": "str", "default": {"sanity": "/root/global-pull-secret.json", "full": "/root/global-pull-secret.json"}, "label": "Pull Secret Path"},
        },
    },
}


CNV_SCENARIO_CATEGORIES = {
    "Resource Limits": {"icon": "📏", "description": "CPU, memory, and disk boundary testing"},
    "Hot-plug": {"icon": "🔌", "description": "Disk and NIC hot-plug testing"},
    "Performance": {"icon": "⚡", "description": "High memory, large disk, minimal resources"},
    "Scale": {"icon": "📊", "description": "VM density and capacity benchmarks"},
    "HCP": {"icon": "☁️", "description": "Hosted Control Planes testing"},
}


# Category display order
CNV_CATEGORY_ORDER = ["Resource Limits", "Hot-plug", "Performance", "Scale", "HCP"]
