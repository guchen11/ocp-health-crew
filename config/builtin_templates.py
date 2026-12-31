"""
Built-in Templates for CNV Scenarios

Pre-configured run templates seeded into the database on first startup.
Each scenario has a sanity (quick validation) and full (regression) variant.
Values for full templates sourced from the CNV 4.22 regression test report.
"""

from config.template_builder import build_template as _tpl
from config.windows_templates import WINDOWS_TEMPLATES


BUILTIN_TEMPLATES = [
    # ─── Maximum virtual CPUs per virtual machine ─────────────────────────
    _tpl(
        name='Sanity - Maximum virtual CPUs per virtual machine',
        description='1 vCPU socket with nproc + stress-ng verification.',
        icon='🔥', mode='sanity', tests=['cpu-limits'], timeout='30m',
        env_vars={
            'cpu_limits.cpuCores': '1',
            'cpu_limits.cpuSockets': '1',
            'cpu_limits.cpuMaxSockets': '1',
            'cpu_limits.bootloaderEfi': 'true',
            'cpu_limits.memory': '512Mi',
            'cpu_limits.storage': '10Gi',
        },
    ),
    _tpl(
        name='Full - Maximum virtual CPUs per virtual machine',
        description='512 vCPUs per VM with nproc + stress-ng verification.',
        icon='🔥', mode='full', tests=['cpu-limits'], timeout='2h',
        env_vars={
            'cpu_limits.cpuCores': '1',
            'cpu_limits.cpuSockets': '512',
            'cpu_limits.cpuMaxSockets': '512',
            'cpu_limits.bootloaderEfi': 'false',
            'cpu_limits.memory': '8Gi',
            'cpu_limits.storage': '10Gi',
        },
    ),

    # ─── Maximum memory per virtual machine ───────────────────────────────
    _tpl(
        name='Sanity - Maximum memory per virtual machine',
        description='2 GiB per VM with free + stress-ng verification.',
        icon='💾', mode='sanity', tests=['memory-limits'], timeout='30m',
        env_vars={
            'memory_limits.memorySize': '2Gi',
            'memory_limits.cpuCores': '4',
            'memory_limits.storage': '20Gi',
        },
    ),
    _tpl(
        name='Full - Maximum memory per virtual machine',
        description='350 GiB per VM with free + stress-ng + memtester.',
        icon='💾', mode='full', tests=['memory-limits'], timeout='4h',
        env_vars={
            'memory_limits.memorySize': '350Gi',
            'memory_limits.cpuCores': '16',
            'memory_limits.storage': '50Gi',
        },
    ),

    # ─── Minimum memory per virtual machine ──────────────────────────────
    # Keep memorySize at 256Mi (the limit under test). Guest workload uses
    # shell CNV_MEM_BURN in cnv-scenarios (no dnf/stress-ng; those OOM at 256Mi).
    _tpl(
        name='Sanity - Minimum memory per virtual machine',
        description='256 MiB per VM with Fedora OS verification (shell memory burn).',
        icon='💾', mode='sanity', tests=['memory-limits'], timeout='30m',
        env_vars={
            'memory_limits.memorySize': '256Mi',
            'memory_limits.cpuCores': '1',
            'memory_limits.storage': '10Gi',
        },
    ),
    _tpl(
        name='Full - Minimum memory per virtual machine',
        description='256 MiB per VM with Fedora OS and shell memory-burn verification.',
        icon='💾', mode='full', tests=['memory-limits'], timeout='1h',
        env_vars={
            'memory_limits.memorySize': '256Mi',
            'memory_limits.cpuCores': '1',
            'memory_limits.storage': '10Gi',
        },
    ),

    # ─── Minimum CPU per virtual machine ─────────────────────────────────
    # Memory must be >= cnv-scenarios sanity default (512Mi). 256Mi OOMs
    # Fedora Cloud cloud-init (dnf install stress-ng) and breaks Phase 4.
    _tpl(
        name='Sanity - Minimum CPU per virtual machine',
        description='1 vCPU with Fedora OS verification.',
        icon='🔥', mode='sanity', tests=['cpu-limits'], timeout='30m',
        env_vars={
            'cpu_limits.cpuCores': '1',
            'cpu_limits.cpuSockets': '1',
            'cpu_limits.cpuMaxSockets': '1',
            'cpu_limits.memory': '512Mi',
            'cpu_limits.storage': '10Gi',
        },
    ),
    _tpl(
        name='Full - Minimum CPU per virtual machine',
        description='1 vCPU with Fedora OS and stress-ng verification.',
        icon='🔥', mode='full', tests=['cpu-limits'], timeout='1h',
        env_vars={
            'cpu_limits.cpuCores': '1',
            'cpu_limits.cpuSockets': '1',
            'cpu_limits.cpuMaxSockets': '1',
            'cpu_limits.memory': '512Mi',
            'cpu_limits.storage': '10Gi',
        },
    ),

    # ─── Minimum disk per virtual machine ────────────────────────────────
    # Guest RAM must be >= cnv-scenarios sanity default (512Mi). 256Mi OOMs
    # Fedora Cloud cloud-init (dnf install fio/hdparm) and breaks guest SSH.
    _tpl(
        name='Sanity - Minimum disk per virtual machine',
        description='256 MiB disk with Fedora OS and lsblk verification.',
        icon='💿', mode='sanity', tests=['disk-limits'], timeout='30m',
        env_vars={
            'disk_limits.diskCount': '1',
            'disk_limits.diskSize': '256Mi',
            'disk_limits.cpuCores': '1',
            'disk_limits.memory': '512Mi',
        },
    ),
    _tpl(
        name='Full - Minimum disk per virtual machine',
        description='256 MiB disk with Fedora OS and lsblk verification.',
        icon='💿', mode='full', tests=['disk-limits'], timeout='1h',
        env_vars={
            'disk_limits.diskCount': '1',
            'disk_limits.diskSize': '256Mi',
            'disk_limits.cpuCores': '1',
            'disk_limits.memory': '512Mi',
        },
    ),

    # ─── Maximum single disk size per virtual machine ─────────────────────
    _tpl(
        name='Sanity - Maximum single disk size per virtual machine',
        description='10 GiB single disk with lsblk + I/O verification.',
        icon='💿', mode='sanity', tests=['disk-limits'], timeout='30m',
        env_vars={
            'disk_limits.diskCount': '1',
            'disk_limits.diskSize': '10Gi',
            'disk_limits.cpuCores': '4',
            'disk_limits.memory': '8Gi',
        },
    ),
    _tpl(
        name='Full - Maximum single disk size per virtual machine',
        description='100 TiB single disk with lsblk + I/O verification.',
        icon='💿', mode='full', tests=['disk-limits'], timeout='4h',
        env_vars={
            'disk_limits.diskCount': '1',
            'disk_limits.diskSize': '100Ti',
            'disk_limits.cpuCores': '16',
            'disk_limits.memory': '32Gi',
        },
    ),

    # ─── Maximum number of disks per virtual machine ───────────────────
    _tpl(
        name='Sanity - VIRTIO Maximum number of disks per virtual machine',
        description='10 pre-attached virtio disks with lsblk verification.',
        icon='💿', mode='sanity', tests=['disk-limits'], timeout='30m',
        env_vars={
            'disk_limits.diskCount': '10',
            'disk_limits.diskSize': '1Gi',
            'disk_limits.cpuCores': '4',
            'disk_limits.memory': '8Gi',
            'disk_limits.diskBus': 'virtio',
            'jobPause': '1m',
        },
    ),
    _tpl(
        name='Sanity - SCSI Maximum number of disks per virtual machine',
        description='10 pre-attached SCSI disks with lsblk verification.',
        icon='💿', mode='sanity', tests=['disk-limits'], timeout='30m',
        env_vars={
            'disk_limits.diskCount': '10',
            'disk_limits.diskSize': '1Gi',
            'disk_limits.cpuCores': '4',
            'disk_limits.memory': '8Gi',
            'disk_limits.diskBus': 'scsi',
            'jobPause': '1m',
        },
    ),
    _tpl(
        name='Full - Maximum number of disks per virtual machine (160 virtio)',
        description='160 pre-attached virtio disks with lsblk verification.',
        icon='💿', mode='full', tests=['disk-limits'], timeout='4h',
        env_vars={
            'disk_limits.diskCount': '160',
            'disk_limits.diskSize': '1Gi',
            'disk_limits.cpuCores': '16',
            'disk_limits.memory': '32Gi',
            'disk_limits.diskBus': 'virtio',
            'jobPause': '2m',
            'maxWaitTimeout': '60m',
        },
    ),
    _tpl(
        name='Full - Maximum number of disks per virtual machine (200 SCSI)',
        description='200 pre-attached SCSI disks with lsblk verification.',
        icon='💿', mode='full', tests=['disk-limits'], timeout='4h',
        env_vars={
            'disk_limits.diskCount': '200',
            'disk_limits.diskSize': '1Gi',
            'disk_limits.cpuCores': '16',
            'disk_limits.memory': '32Gi',
            'disk_limits.diskBus': 'scsi',
            'jobPause': '2m',
            'maxWaitTimeout': '30m',
        },
    ),

    # ─── Maximum number of hot-pluggable disks per virtual machine ───────
    _tpl(
        name='Sanity - Maximum number of hot-pluggable disks per virtual machine',
        description='15 hot-pluggable disks with OS validation and persistence.',
        icon='🔌', mode='sanity', tests=['disk-hotplug'], timeout='30m',
        env_vars={
            'disk_hotplug.diskCount': '15',
            'disk_hotplug.pvcSize': '2Gi',
            'disk_hotplug.cpuCores': '2',
            'disk_hotplug.memory': '4Gi',
            'disk_hotplug.hotplugTimeout': '15m',
        },
    ),
    _tpl(
        name='Full - Maximum number of hot-pluggable disks per virtual machine',
        # KubeVirt caps volumes/disks at 256 total. VM already has rootdisk +
        # cloudinitdisk, so max hotplug is 254 (not 255/256).
        description='254 hot-pluggable disks (SCSI) with OS validation and persistence.',
        icon='🔌', mode='full', tests=['disk-hotplug'], timeout='4h',
        env_vars={
            'disk_hotplug.diskCount': '254',
            'disk_hotplug.pvcSize': '1Gi',
            'disk_hotplug.cpuCores': '16',
            'disk_hotplug.memory': '32Gi',
            'disk_hotplug.hotplugTimeout': '30m',
        },
    ),

    # ─── Add 28 vNICS to a VM ────────────────────────────────────────────
    _tpl(
        name='Sanity - Add 28 vNICS to a VM',
        description='5 NICs with bridge + VLAN attachment.',
        icon='🌐', mode='sanity', tests=['nic-hotplug'], timeout='30m',
        env_vars={
            'nic_hotplug.nicCount': '5',
            'nic_hotplug.cpuCores': '4',
            'nic_hotplug.memory': '8Gi',
        },
    ),
    _tpl(
        name='Full - Add 28 vNICS to a VM',
        description='28 NICs with NNCP, NAD, and IP verification.',
        icon='🌐', mode='full', tests=['nic-hotplug'], timeout='2h',
        env_vars={
            'nic_hotplug.nicCount': '28',
            'nic_hotplug.cpuCores': '16',
            'nic_hotplug.memory': '64Gi',
        },
    ),

    # ─── Maximum number of defined VMs ────────────────────────────────────
    # vmMemory 256Mi is intentional density sizing (Alpine; no package install).
    _tpl(
        name='Sanity - Maximum number of defined VMs',
        description='30 VMs across 2 namespaces, multi-node.',
        icon='📊', mode='sanity', tests=['per-host-density'], timeout='1h',
        env_vars={
            'per_host_density.vmsPerNamespace': '15',
            'per_host_density.namespaceCount': '2',
            'per_host_density.scaleMode': 'multi-node',
            'per_host_density.percentage_of_vms_to_validate': '50',
            'per_host_density.max_ssh_retries': '60',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'per_host_density.sleepBetweenPhases': '1m',
            'maxWaitTimeout': '45m',
        },
    ),
    _tpl(
        name='Full - Maximum number of defined VMs',
        description='10,000 VMs across 20 namespaces, multi-node.',
        icon='📊', mode='full', tests=['per-host-density'], timeout='48h',
        env_vars={
            'per_host_density.vmsPerNamespace': '500',
            'per_host_density.namespaceCount': '20',
            'per_host_density.scaleMode': 'multi-node',
            'per_host_density.percentage_of_vms_to_validate': '10',
            'per_host_density.max_ssh_retries': '240',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'per_host_density.sleepBetweenPhases': '2m',
            'maxWaitTimeout': '48h',
            'jobPause': '2m',
        },
    ),

    # ─── Maximum number of VMs per host ───────────────────────────────────
    _tpl(
        name='Sanity - Maximum number of VMs per host',
        description='30 VMs on a single node, cordon remaining workers.',
        icon='📊', mode='sanity', tests=['per-host-density'], timeout='1h',
        env_vars={
            'per_host_density.vmsPerNamespace': '30',
            'per_host_density.namespaceCount': '1',
            'per_host_density.scaleMode': 'single-node',
            'per_host_density.percentage_of_vms_to_validate': '50',
            'per_host_density.max_ssh_retries': '60',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'per_host_density.sleepBetweenPhases': '1m',
            'maxWaitTimeout': '45m',
        },
    ),
    _tpl(
        name='Full - Maximum number of VMs per host',
        description='460 VMs on a single node, cordon remaining workers.',
        icon='📊', mode='full', tests=['per-host-density'], timeout='12h',
        env_vars={
            'per_host_density.vmsPerNamespace': '460',
            'per_host_density.namespaceCount': '1',
            'per_host_density.scaleMode': 'single-node',
            'per_host_density.percentage_of_vms_to_validate': '10',
            'per_host_density.max_ssh_retries': '240',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'per_host_density.sleepBetweenPhases': '2m',
            'maxWaitTimeout': '30m',
            'jobPause': '2m',
        },
    ),

    # ─── Scale out with 500 Namespaces ────────────────────────────────────
    _tpl(
        name='Sanity - Scale out with 500 Namespaces',
        description='10 namespaces with 1 VM each, multi-node.',
        icon='📊', mode='sanity', tests=['per-host-density'], timeout='1h',
        env_vars={
            'per_host_density.vmsPerNamespace': '1',
            'per_host_density.namespaceCount': '10',
            'per_host_density.scaleMode': 'multi-node',
            'per_host_density.percentage_of_vms_to_validate': '50',
            'per_host_density.max_ssh_retries': '60',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'maxWaitTimeout': '45m',
        },
    ),
    _tpl(
        name='Full - Scale out with 500 Namespaces',
        description='500 namespaces with 1 VM each, multi-node.',
        icon='📊', mode='full', tests=['per-host-density'], timeout='12h',
        env_vars={
            'per_host_density.vmsPerNamespace': '1',
            'per_host_density.namespaceCount': '500',
            'per_host_density.scaleMode': 'multi-node',
            'per_host_density.percentage_of_vms_to_validate': '10',
            'per_host_density.max_ssh_retries': '240',
            'per_host_density.vmMemory': '256Mi',
            'per_host_density.vmCpuRequest': '100m',
            'maxWaitTimeout': '30m',
        },
    ),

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

    # ─── Requested IP on Primary UDN ───────────────────────────────────────
    _tpl(
        name='Sanity - Requested IP on Primary UDN',
        description='2 CirrOS VMs with requested IP, VMI, IPAM, and guest validation.',
        icon='🌐', mode='sanity', tests=['requested-ip-udn'], timeout='30m',
        env_vars={
            'requested_ip_udn.vmCount': '2',
            'requested_ip_udn.udnName': 'scale-test-udn',
            'requested_ip_udn.udnSubnet': '172.16.0.0/16',
            'requested_ip_udn.subnetPrefix': '172.16.0',
            'requested_ip_udn.ipOffset': '2',
            'requested_ip_udn.memory': '256Mi',
            'requested_ip_udn.validateSSH': 'true',
            'requested_ip_udn.sshSamplePercent': '100',
            'requested_ip_udn.maxSshRetries': '10',
            'requested_ip_udn.sshRetryDelaySeconds': '5',
            'requested_ip_udn.udnPause': '15s',
        },
    ),
    _tpl(
        name='Full - Requested IP on Primary UDN',
        description='100 CirrOS VMs with requested IP allocation and sampled guest validation.',
        icon='🌐', mode='full', tests=['requested-ip-udn'], timeout='2h',
        env_vars={
            'requested_ip_udn.vmCount': '100',
            'requested_ip_udn.udnName': 'scale-test-udn',
            'requested_ip_udn.udnSubnet': '172.16.0.0/16',
            'requested_ip_udn.subnetPrefix': '172.16.0',
            'requested_ip_udn.ipOffset': '2',
            'requested_ip_udn.memory': '256Mi',
            'requested_ip_udn.validateSSH': 'true',
            'requested_ip_udn.sshSamplePercent': '25',
            'requested_ip_udn.maxSshRetries': '10',
            'requested_ip_udn.sshRetryDelaySeconds': '5',
            'requested_ip_udn.udnPause': '15s',
        },
    ),

    # ─── HCP & ACM ───────────────────────────────────────────────────────
    _tpl(
        name='Sanity - HCP & ACM',
        description='50 HCP worker nodes across 1 hosted cluster.',
        icon='☁️', mode='sanity', tests=['hcp-scale'], timeout='2h',
        env_vars={
            'hcp.clusterCount': '1',
            'hcp.workersPerCluster': '50',
            'hcp.workerCpu': '1',
            'hcp.workerMemory': '4Gi',
            'hcp.workerRootVolume': '16Gi',
        },
    ),
    _tpl(
        name='Full - HCP & ACM',
        description='600 HCP worker nodes across 3 hosted clusters.',
        icon='☁️', mode='full', tests=['hcp-scale'], timeout='12h',
        env_vars={
            'hcp.clusterCount': '3',
            'hcp.workersPerCluster': '200',
            'hcp.workerCpu': '1',
            'hcp.workerMemory': '4Gi',
            'hcp.workerRootVolume': '16Gi',
        },
    ),
] + WINDOWS_TEMPLATES
