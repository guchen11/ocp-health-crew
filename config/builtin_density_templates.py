"""Sanity/Full templates for snapshot density scenarios (CNV-104702 / CNV-104705)."""

from config.template_builder import build_template as _tpl


DENSITY_TEMPLATES = [
    # ─── Direct Snapshot Density (CNV-104705) ──────────────────────────────
    _tpl(
        name='Sanity - Direct Snapshot Density',
        description='2 VMs via VolumeSnapshot PVC dataSource (no CDI hot path).',
        icon='📸', mode='sanity', tests=['direct-snapshot-density'], timeout='30m',
        env_vars={
            'direct_snapshot_density.vmsPerNamespace': '2',
            'direct_snapshot_density.namespaceCount': '1',
            'direct_snapshot_density.scaleMode': 'multi-node',
            'direct_snapshot_density.percentage_of_vms_to_validate': '100',
            'direct_snapshot_density.max_ssh_retries': '8',
            'direct_snapshot_density.vmMemory': '256Mi',
            'direct_snapshot_density.vmCpuRequest': '100m',
            'direct_snapshot_density.vmCpuLimit': '1000m',
            'direct_snapshot_density.sourceStorageSize': '5120',
            'direct_snapshot_density.vmStorageSize': '5120',
            'direct_snapshot_density.volumeSnapshotClassName': (
                'ocs-storagecluster-rbdplugin-snapclass'
            ),
            'maxWaitTimeout': '15m',
            'jobPause': '10s',
        },
    ),
    _tpl(
        name='Full - Direct Snapshot Density',
        description='20 VMs via VolumeSnapshot PVC dataSource (no CDI hot path).',
        icon='📸', mode='full', tests=['direct-snapshot-density'], timeout='3h',
        env_vars={
            'direct_snapshot_density.vmsPerNamespace': '20',
            'direct_snapshot_density.namespaceCount': '1',
            'direct_snapshot_density.scaleMode': 'multi-node',
            'direct_snapshot_density.percentage_of_vms_to_validate': '25',
            'direct_snapshot_density.max_ssh_retries': '16',
            'direct_snapshot_density.vmMemory': '256Mi',
            'direct_snapshot_density.vmCpuRequest': '100m',
            'direct_snapshot_density.vmCpuLimit': '1000m',
            'direct_snapshot_density.sourceStorageSize': '5120',
            'direct_snapshot_density.vmStorageSize': '5120',
            'direct_snapshot_density.volumeSnapshotClassName': (
                'ocs-storagecluster-rbdplugin-snapclass'
            ),
            'maxWaitTimeout': '2h',
            'jobPause': '1m',
        },
    ),

    # ─── Snapshot Clone Density (CNV-104702 / Purti path) ─────────────────
    _tpl(
        name='Sanity - Snapshot Clone Density',
        description='2 VMs via DV source.snapshot (Purti / CNV-95003 path).',
        icon='💾', mode='sanity', tests=['snapshot-clone-density'], timeout='30m',
        env_vars={
            'snapshot_clone_density.vmsPerNamespace': '2',
            'snapshot_clone_density.namespaceCount': '1',
            'snapshot_clone_density.scaleMode': 'multi-node',
            'snapshot_clone_density.cloneSource': 'snapshot',
            'snapshot_clone_density.percentage_of_vms_to_validate': '100',
            'snapshot_clone_density.max_ssh_retries': '8',
            'snapshot_clone_density.vmMemory': '256Mi',
            'snapshot_clone_density.vmCpuRequest': '100m',
            'snapshot_clone_density.vmCpuLimit': '1000m',
            'snapshot_clone_density.sourceStorageSize': '5120',
            'snapshot_clone_density.vmStorageSize': '5120',
            'snapshot_clone_density.volumeSnapshotClassName': (
                'ocs-storagecluster-rbdplugin-snapclass'
            ),
            'maxWaitTimeout': '15m',
            'jobPause': '10s',
        },
    ),
    _tpl(
        name='Full - Snapshot Clone Density',
        description='20 VMs via DV source.snapshot (Purti / CNV-95003 path).',
        icon='💾', mode='full', tests=['snapshot-clone-density'], timeout='3h',
        env_vars={
            'snapshot_clone_density.vmsPerNamespace': '20',
            'snapshot_clone_density.namespaceCount': '1',
            'snapshot_clone_density.scaleMode': 'multi-node',
            'snapshot_clone_density.cloneSource': 'snapshot',
            'snapshot_clone_density.percentage_of_vms_to_validate': '25',
            'snapshot_clone_density.max_ssh_retries': '16',
            'snapshot_clone_density.vmMemory': '256Mi',
            'snapshot_clone_density.vmCpuRequest': '100m',
            'snapshot_clone_density.vmCpuLimit': '1000m',
            'snapshot_clone_density.sourceStorageSize': '5120',
            'snapshot_clone_density.vmStorageSize': '5120',
            'snapshot_clone_density.volumeSnapshotClassName': (
                'ocs-storagecluster-rbdplugin-snapclass'
            ),
            'maxWaitTimeout': '2h',
            'jobPause': '1m',
        },
    ),
]
