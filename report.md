# Kernel security fast-track

**Events this run**

- added 6.18: 2 patch(es)
- retired 6.18: 1 patch(es) (landed upstream or superseded)

## 6.18 (base 6.18.66, `2c7bb1d0212c`)

Already in tree: 147 · Other architectures (not built): 5 · cve/ backports no longer needed: 11

### Included (113)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-43042 | `629ec78ef860` | stable-queue | mpls: add seqcount to protect the platform_label{,s} pair |
|  | CVE-2026-98284 | `ceac0de741bf` | stable-queue | netlink: do not free nlk->groups while lockless readers can use it |
|  | CVE-2026-74752 | `3dbb44d88b1e` | stable-queue | sctp: validate cookie AUTH state before use |
|  | CVE-2026-98427 | `7f4a5ec6258f` | stable-queue | net/sched: codel: bound the dropping loop per dequeue call |
|  | CVE-2026-98558 | `06e3f54e8b22` | stable-queue | net: flush skb_defer_nodes in dev_cpu_dead() |
|  | CVE-2026-93044 | `34746b5a84ec` | stable-queue | bpf: Disallow interpreter fallback for arena-related insns |
|  | CVE-2026-93270 | `7a0855e73757` | stable-queue | bpf: Disallow interpreter fallback for BPF_ADDR_PERCPU insn |
|  | CVE-2026-143156 | `1fa415883c37` | stable-queue | xprtrdma: serialize unmap_sync with xprt_disconnect |
|  | CVE-2026-143128 | `c164a431a646` | stable-queue | net: wait for in-flight device unregistrations before netns dismantle |
|  | CVE-2026-143075 | `9b6e9d6a1109` | stable-queue | tracing/probes: Fix BTF bitfield parsing and out-of-bounds buffer write |
|  | CVE-2026-143120 | `868c886f45f7` | stable-queue | Bluetooth: btusb: fix use-after-free in force_poll_sync |
|  | CVE-2026-143073 | `989f47c56e48` | stable-queue | wifi: mac80211_hwsim: ignore non-generic netlink releases |
|  | CVE-2026-143028 | `c834161ded1a` | stable-queue | dm: fix use-after-free when dm_get_device() widens the open mode |
|  | CVE-2026-142957 | `36eeb26031e9` | stable-queue | iio: temperature: hid-sensor-temperature: Use per-instance callbacks |
|  | CVE-2026-143042 | `f02d249e9756` | stable-queue | smb: client: hold server ref while queueing reconnect work |
|  | CVE-2026-143032 | `0e85145af984` | stable-queue | smb: client: don't write back through O_DIRECT handles |
|  | CVE-2026-142961 | `bbe4f3f668ba` | stable-queue | iio: humidity: hid-sensor-humidity: Use per-instance callbacks |
|  | CVE-2026-98788 | `f35e3b578422` | stable-queue | futex: Fix private hash use-after-free on resize |
|  | CVE-2026-46017 | `3bac01168982` | mainline | mm: fix deferred split queue races during migration |
|  | CVE-2026-98376 | `593980175389` | mainline | bpf: Use array_map_meta_equal for percpu array inner map replacement |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-98332 | `6f0a100df853` | mainline | wifi: mac80211: only operate on TDLS peers in the TDLS code |
|  | CVE-2026-138833 | `d350956d829f` | mainline | proc/task_mmu: handle special PMDs in clear_refs and pagemap |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98824 | `6bdcdb31318c` | mainline | wifi: mac80211: validate TX status rate metadata |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-98966 | `184b5ddf82d4` | mainline | bonding: fix the program leak when XDP is replaced |
|  | CVE-2026-100073 | `46e8e31771f4` | claude | ext4: fix transaction overflow during writeback |
|  | CVE-2026-43174 | `5d540e450895` | claude | io_uring/zcrx: fix post open error handling |
|  | CVE-2026-43326 | `415cb193bb97` | claude | sched_ext: Fix SCX_KICK_WAIT deadlock by deferring wait to balance callback |
|  | CVE-2026-46153 | `fc69decc811b` | claude | 8021q: use RCU for egress QoS mappings |
|  | CVE-2026-46153 | `7dddc74af369` | claude | 8021q: delete cleared egress QoS mappings |
|  | CVE-2026-53091 | `7fb4c1967011` | claude | net: pull headers in qdisc_pkt_len_segs_init() |
|  | CVE-2026-53106 | `350de5b8a9be` | claude | bpf: Do not allow deleting local storage in NMI |
|  | CVE-2026-63977 | `—` | claude | dpll: export __dpll_device_change_ntf() for use under dpll_lock |
|  | CVE-2026-63977 | `d733f519f644` | claude | dpll: zl3073x: use __dpll_device_change_ntf() and remove change_work |
|  | CVE-2026-68103 | `a609b6278bf3` | claude | drm/amdgpu: reject mapping a reserved doorbell to a new queue |
|  | CVE-2026-68103 | `—` | claude | drm/amdgpu: free queue when userq fence driver alloc fails |
|  | CVE-2026-68447 | `426ffae6ecc7` | claude | drm/amdkfd: clamp v9 CRIU control stack checkpoint copy to BO size |
|  | CVE-2026-72397 | `828cd614e2af` | claude | hwmon: (pmbus/core) honor vrm_version in pmbus_data2reg_vid() |
|  | CVE-2026-74272 | `4dd86ca99ffc` | claude | cxl/region: Resolve region deletion races |
|  | CVE-2026-74354 | `80b89d0226a0` | claude | bpf: Take mmap_lock in zap_pages() |
|  | CVE-2026-74419 | `6e87001fe19f` | claude | accel/amdxdna: Adjust size for copy_to_user() |
|  | CVE-2026-74533 | `af24e338bf5d` | claude | Bluetooth: ISO: fix race of kfree vs kref_get_unless_zero |
|  | CVE-2026-80899 | `c37460cd9b2f` | claude | erofs: remove fscache backend entirely |
|  | CVE-2026-89584 | `14b007e17881` | claude | block: validate user space vectors during extraction |
|  | CVE-2026-89584 | `b0d8d56b7c93` | claude | block: Fix start and length check added to |
|  | CVE-2026-89772 | `5376c9db4536` | claude | btrfs: write-protect folios during data writeback |
|  | CVE-2026-89788 | `5258572aa5fd` | claude | ksmbd: fix share_conf UAF in tree_conn disconnect |
|  | CVE-2026-89805 | `df72e55e754c` | claude | drm/pagemap: Fix folio allocation fallback and use-after-put |
|  | CVE-2026-90098 | `b62793a7baee` | claude | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-90256 | `2b66c83ff175` | mainline | Bluetooth: L2CAP: use proto_lock for l2cap_data to fix l2cap_disconn_ind |
|  | CVE-2026-90320 | `2cf82b46d5e4` | claude | ocfs2: validate external xattr entries when reading metadata |
|  | CVE-2026-93047 | `fa98563ab00d` | claude | drm/v3d: Associate BOs with every job that accesses them |
|  | CVE-2026-93135 | `9a6df65d5c6a` | claude | bpf: Introduce jit_required flag and remove bpf_prog_has_kfunc_call() |
|  | CVE-2026-93135 | `f1c27922576e` | claude | bpf: Reject programs with inlined helpers if JIT is not available |
|  | CVE-2026-93181 | `174f0582e38a` | claude | perf/x86/intel/uncore: Fix uncore_box ref/unref ordering |
|  | CVE-2026-93216 | `90f095b816e2` | claude | mm/page_owner: use memcg_data snapshot to avoid TOCTOU in print_page_owner_memcg() |
|  | CVE-2026-97563 | `5be5bdda5863` | claude | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-98106 | `c4126f1db36e` | claude | drm/pagemap: Prevent double migration of device pages |
|  | CVE-2026-98153 | `—` | claude | nvme: set ns->head in nvme_alloc_ns_head |
|  | CVE-2026-98153 | `56e1c6bbe4bb` | claude | nvme: fix racy access to FDP placement id array |
|  | CVE-2026-98318 | `23c240d9509e` | claude | smb: client: validate absolute native symlink targets before NT fixups |
|  | CVE-2026-98333 | `78183e833195` | claude | wifi: mac80211: reset the LED state when ifup fails |
|  | CVE-2026-98338 | `708f9d43d6a2` | claude | wifi: cfg80211: ibss: ref BSS entry for joined event |
|  | CVE-2026-98431 | `a44a3f175eae` | claude | RDMA/uverbs: Fix mmap_lock/disassociation_lock circular dependency |
|  | CVE-2026-98436 | `9480dd7ec3fc` | claude | accel/amdxdna: Disable device buffer exporting |
|  | CVE-2026-98444 | `ffb48dccce19` | claude | xfs: drop dquot flush lock when we can't find a buffer to flush |
|  | CVE-2026-98562 | `3173cba11701` | claude | net: libwx: fix races in Tx timestamp handling |
|  | CVE-2026-98589 | `a6c1edfbe240` | claude | bpf: Reject pkt arguments in mutating subprogs |
|  | CVE-2026-98599 | `79a9172f3ab4` | claude | bpf: Reject non-negative offsets in stack_slot_obj_get_spi() |
|  | CVE-2026-98617 | `b5d9e9d4d0c1` | claude | eth: fbnic: use the Rx queue napi pointer to find the napi vector |
|  | CVE-2026-98628 | `261b61d3735b` | claude | bpf: Make post-verification instruction rewrites killable |
|  | CVE-2026-98747 | `499485a67fba` | claude | serial: core: fix NULL pointer dereference in serial_core_unregister_port() |
|  | CVE-2026-98789 | `fbd97dd1d3ce` | claude | bpf: Fix objects stuck in free_by_rcu_ttrace |
|  | CVE-2026-98806 | `056994563935` | claude | octeontx2-pf: Fix aura BPID assignment when CONFIG_DCB is enabled |
|  | CVE-2026-98814 | `72ece656abd4` | claude | nvme: fix command effects log lifetime for multipath heads |
|  | CVE-2026-98816 | `ad139384ecdd` | claude | bpf: Fix overflow of jump offset in constant blinding |
|  | CVE-2026-98818 | `af2fb3ee6679` | claude | mm/slab: do not wake up kswapd in __kfree_rcu_sheaf() |
|  | CVE-2026-98926 | `8fa813b7fd1e` | claude | drm/amd/display: Remove sink usage from DPMS |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | claude | drm/vc4: Disable the V3D interrupt across runtime suspend |
|  | CVE-2026-98951 | `59052a88ba5f` | claude | riscv: ptrace: Zero-initialize regset buffers before copyin |
|  | CVE-2026-98960 | `51562a8cb116` | claude | btrfs: don't stash io_uring encoded data across -EAGAIN |
|  | CVE-2026-98972 | `e06b678e3b4e` | claude | cgroup/cpuset: Don't access cpuset_cgrp_subsys.root in is_in_v2_mode() |
|  | CVE-2026-90321 | `8914a3330b72` | claude | ocfs2: validate inline xattrs during inode block validation |
|  | CVE-2026-98815 | `—` | claude | nvme: add nvme_get_ns_head() |
|  | CVE-2026-98815 | `9952f3882ecb` | claude | nvme: fix cdev lifetime |
|  | CVE-2026-99151 | `55a67aa89342` | claude | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions |
|  | CVE-2026-98420 | `d7fd1f98607f` | claude | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-98118 | `fed0b33e6c58` | claude | netfs: Fix readahead synchronisation issues by loading all folios upfront |
|  | CVE-2026-98124 | `448ba0ae65ca` | claude | smb/client: invalidate fscache for fallocate range operations |
|  | CVE-2026-72377 | `81e985b4c3a6` | claude | afs: Remove setting of AS_RELEASE_ALWAYS for symlinks and mountpoints |
|  | CVE-2026-98125 | `01261a6fa48b` | claude | smb/client: fix stale page cache in insert/collapse range |
|  | CVE-2026-98115 | `d12168084c8c` | claude | ksmbd: safely drain sessions during logoff |
|  | CVE-2026-98115 | `636abbe7a66d` | claude | ksmbd: fix sparc build with atomic work state |
|  | CVE-2026-98813 | `ab39974240a0` | claude | bpf: Hold map BTF for the memory allocator destructor record |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-64160 | `—` | claude | cifs: Fix undefined variables |
|  | CVE-2026-99586 | `84c6089a365f` | claude | iommu/arm-smmu-v3: Handle ARM erratum for CONT under invalidation with SVA |
|  | CVE-2026-99472 | `da260bcb56fe` | claude | KVM: pfncache: use a dedicated invalidation sequence for cache refresh |
|  | CVE-2026-99381 | `531aa4239b0d` | claude | smb: client: reject short or out-of-range FIND response parameters |
|  | CVE-2026-99792 | `2ff3730998b0` | claude | smb/server: prevent file publication after tree disconnect |
|  | CVE-2026-98799 | `17637e1a581a` | claude | bpf: Skip detached progs in trampoline images that are still in use |
|  | CVE-2026-139085 | `608e0b7a675b` | claude | Bluetooth: L2CAP: add l2cap_chan_close_unlocked() and locking helpers |
|  | CVE-2026-139085 | `79ff49a72c06` | claude | Bluetooth: L2CAP: fix race condition in l2cap_sock_shutdown() |
|  | CVE-2026-139483 | `4c3cf4a8b150` | claude | wifi: mt76: serialize scan-link teardown with dev->mutex |
|  | CVE-2026-139483 | `49701802948a` | claude | wifi: mt76: keep beacons from queueing the scan work during an abort |
|  | CVE-2026-139435 | `b91a661514f3` | claude | block: unpin all pages of a bvec in bio_iov_iter_align_down() |
|  | CVE-2026-99934 | `085bb18a0b91` | claude | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-99975 | `10463bcd4349` | claude | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-139082 | `32d86e048d8e` | mainline | Bluetooth: L2CAP: hold conn->lock for __l2cap_ecred_conn_rsp_defer |
|  | CVE-2026-139084 | `a69dd52612ea` | claude | Bluetooth: 6lowpan: use l2cap_chan_close_unlocked() |

### Needs a backport (78)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-139188 | `c6648c9f3b51` | stable-queue | net: harden qdisc_pkt_len_segs_init() against malicious GSO packets |
| set adds bug 7fb4c1967011 | CVE-2026-99636 | `35d2d6e5ac0d` | stable-queue | net: reject a negative TCP header offset in qdisc_pkt_len_segs_init() |
|  | CVE-2026-143153 | `2b9fd1a0abf0` | stable-queue | tcp: free saved_syn after an RCU grace period |
|  | CVE-2026-143094 | `d04ad85dd801` | stable-queue | spi: tegra210-quad: Unmap DMA buffers on transfer timeout |
|  | CVE-2026-143052 | `7031366be218` | stable-queue | ovl: do not read the flags of a put upper dentry in lookup |
|  | CVE-2026-143051 | `f1b7e5534854` | stable-queue | ovl: fix leak of lowerdata redirect on ovl_get_inode() failure |
|  | CVE-2026-72210 | `18760a74ef7c` | mainline | ntfs: fix off-by-one in mapping pairs decoding bounds checks |
|  | CVE-2026-72377 | `81e985b4c3a6` | mainline | afs: Remove setting of AS_RELEASE_ALWAYS for symlinks and mountpoints |
|  | CVE-2026-139079 | `33154da9f780` | mainline | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-139080 | `415ad9147484` | mainline | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-139772 | `09351db90a28` | mainline | sched/core: Don't proxy-exec unmatched cookie lock owners |
|  | CVE-2026-139738 | `4de5a8a0eddd` | mainline | wifi: ath12k: fix DMA unwind for ext MSDU descriptor retry |
|  | CVE-2026-142930 | `6c40719489c8` | mainline | wifi: ath12k: fix stale skb pointers after aligned TX payload shift |
|  | CVE-2026-139671 | `f2751f8754ae` | mainline | accel/amdxdna: do not warn when a sync request is rejected |
|  | CVE-2026-143420 | `26564d25cd81` | mainline | iommu/arm-smmu-v3-iommufd: Reject unsupported bits in invalidation commands |
|  | CVE-2026-98118 | `fed0b33e6c58` | mainline | netfs: Fix readahead synchronisation issues by loading all folios upfront |
|  | CVE-2026-139774 | `6a1f6cb7593a` | mainline | accel/amdxdna: Fix possible use-after-free when freeing device BO |
|  | CVE-2026-143390 | `843a011534b0` | mainline | wifi: ath12k: Fix failure to create ath12k_dp_peer on MLO reconnect |
|  | CVE-2026-100007 | `5d0e57ea8e37` | mainline | ntfs: persist the dirty state after the final put_super() commits |
|  | CVE-2026-139547 | `c7cd8be3d72f` | mainline | bpf: arena: Allocate the fault-in page outside the lock |
|  | CVE-2026-139566 | `66444f06a9fe` | mainline | ice: rebuild ring stats arrays instead of reallocating them in place |
|  | CVE-2026-139565 | `f1c3b87896e6` | mainline | ice: size ring stats arrays from the final queue count |
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |
|  | CVE-2026-139455 | `b72a03ebd958` | mainline | cxl/core: Hold the dport host lock across dport lookup and use |
|  | CVE-2026-143299 | `e498eb93f961` | mainline | virtio_ring: use shadow flags when detaching split descriptors |
|  | CVE-2026-139434 | `3e32932d3626` | mainline | accel/amdxdna: Reject device heap BO when dev_mem_size is not set |
|  | CVE-2026-142815 | `c0632d2010ff` | mainline | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142814 | `14ad1f21fbf0` | mainline | ksmbd: retry break notifications on another connection |
|  | CVE-2026-139402 | `a80597900b8a` | mainline | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-143250 | `78945c8c44bb` | mainline | drm/xe/guc: Protect timeout handling from device unplug |
|  | CVE-2026-99873 | `1233dd17f99c` | mainline | drm/amdkfd: tear down KFD processes before early fini_sw on disconnect |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | mainline | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-139321 | `c6dc0a288d4e` | mainline | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-139310 | `070a96b2a98f` | mainline | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-139304 | `3e6d7522af2c` | mainline | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-139296 | `f693030a187b` | mainline | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-139194 | `c0189e75d3b8` | mainline | cgroup/cpuset: Don't allow a child root partition under an isolated parent |
|  | CVE-2026-143383 | `fe74d991f338` | mainline | wifi: ath12k: set MSDU payload correctly |
|  | CVE-2026-139251 | `9b5ce4345bf4` | mainline | sched_ext: Use irq_work for deferred actions with proxy execution |
|  | CVE-2026-143316 | `5d005ded2cb1` | mainline | Bluetooth: L2CAP: Hold incoming data until encryption key size is known |
|  | CVE-2026-139204 | `d09c2aa3109f` | mainline | bpf: Track borrowed iterator results by default |
|  | CVE-2026-143259 | `0c93e25ef11a` | mainline | sched/deadline: Fix this_bw on class change of a dying task |
|  | CVE-2026-139192 | `d3873b45bea4` | mainline | cgroup/cpuset: Fix incorrect effective_cpus bug in update_cpumasks_hier() |
|  | CVE-2026-143291 | `f5128a767261` | mainline | can: dev: can_tdc_fill_info(): don't read automatic TDCV if interface is down |
|  | CVE-2026-139165 | `a43e0718a4ab` | mainline | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-143038 | `fb39fbd782bc` | mainline | smb: client: retry writeback on interrupts and allocation failures |
|  | CVE-2026-143312 | `ebc4f217c1fb` | mainline | Bluetooth: SMP: Protect link keys during LTK derivation |
|  | CVE-2026-143311 | `add463a65802` | mainline | Bluetooth: SMP: Protect LTK encryption with RCU |
|  | CVE-2026-143339 | `e9aeaa63fd94` | mainline | erofs: apply the stacked fs check to extra file-backed devices |
|  | CVE-2026-143289 | `787268686c64` | mainline | ipmr, ip6mr: queue netlink route queries out of band |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-143367 | `91068ed2d3ee` | mainline | bpf, x86: Fix bpf_throw() in a prog with a private stack |
|  | CVE-2026-143085 | `9ce6fca02867` | mainline | sched_ext: Fix stale pick when the donor changes during dispatch |
|  | CVE-2026-143306 | `1ddffb57b362` | mainline | bpf: Emit timed may_goto for JITed progs only |
|  | CVE-2026-143278 | `a0fe1a3f390a` | mainline | ipv6: Flush rt->from in rt6_uncached_list_flush_dev(). |
| does not build | CVE-2026-143261 | `309f7a5585ae` | mainline | libfs: walk offset directories in offset order |
|  | CVE-2026-143363 | `52498f14c2d2` | mainline | bpf: Don't let bpf_arena_free_pages() see a half-set user range |
|  | CVE-2026-143358 | `c1ca06e48e88` | mainline | bpf: Set a dst for test runs of lwt_in progs |
|  | CVE-2026-143353 | `95f1d5e4abb7` | mainline | bpf: Don't let lwt_in progs call into IPv6 when it is disabled |
|  | CVE-2026-143323 | `4c2e0751d5e6` | mainline | sched_ext: Reject scx_bpf_destroy_dsq() in tracing programs |
|  | CVE-2026-143324 | `92b5ce3ca5b7` | mainline | bpf: Don't move a MAP_FIXED address in arena_get_unmapped_area() |
|  | CVE-2026-143214 | `67869597fab0` | mainline | net: mana: fix XDP_REDIRECT of pre-allocated RX buffers |
|  | CVE-2026-143293 | `d53c1a12ff1c` | mainline | virtio_blk: freeze the virtqueue layout at probe time |
|  | CVE-2026-143053 | `82028344caee` | mainline | gpiolib: synchronize updates of descriptor labels |
|  | CVE-2026-143207 | `d9e4ac08ea89` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec policy creation |
|  | CVE-2026-143206 | `0d09de8e4f11` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec state creation |
|  | CVE-2026-143060 | `20bed0d6ff62` | mainline | ksmbd: evaluate the DACL in order for explicit access requests |
|  | CVE-2026-143200 | `8b4ddd28ec5b` | mainline | erofs: reset buf->off in erofs_init_metabuf() |
|  | CVE-2026-143188 | `201f0531e413` | mainline | tls: Break the connection after a burst of empty data records |
|  | CVE-2026-143187 | `db6a6c6863bd` | mainline | tls: Consume empty data records in tls_sw_splice_read() |
|  | CVE-2026-143194 | `700a332c3fe3` | mainline | sched_ext: Reject DSQ iterator kfuncs in tracing programs |
|  | CVE-2026-74314 | `a3a81d247651` | mainline | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-98288 | `15989abd74f1` | mainline | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-98869 | `7ce090afbf72` | mainline | bpf: Infer zext_dst based on static register liveness analysis |
|  | CVE-2026-23295 | `1aa82181a3c2` | mainline | accel/amdxdna: Fix dead lock for suspend and resume |
|  | CVE-2026-98800 | `0fb5751a6e41` | mainline | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |

### cve/ backport does not apply on this base (7)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-74314 | `a3a81d247651` | claude | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-98869 | `d977dca7d073` | claude | bpf: Extract is_addr_space_cast32() utility function |
|  | CVE-2026-98869 | `ef1ddbfcfaef` | claude | bpf: Track upper 32-bit register halves' liveness in compute_live_registers() |
|  | CVE-2026-98869 | `7ce090afbf72` | claude | bpf: Infer zext_dst based on static register liveness analysis |
|  | CVE-2026-23295 | `1aa82181a3c2` | claude | accel/amdxdna: Fix dead lock for suspend and resume |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |

### Not affected (reviewed) (25)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2025-68226 | `abd29b6e17a9` | mainline | smb: client: fix incomplete backport in cfids_invalidation_worker() — stable-only fix; no cfids_invalidation_worker(), laundromat worker drops the ref |
|  | CVE-2026-52945 | `168ee1549fa2` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `cfdb22762f90` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `42bc3f45425b` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `e94b369ff82f` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-23288 | `1110a949675e` | mainline | accel/amdxdna: Fix out-of-bounds memset in command slot handling — memset from 3d32eb7a5ecf not in 6.18; slot space checked first |
|  | CVE-2026-43446 | `6b13cb8f48a4` | mainline | accel/amdxdna: Fix runtime suspend deadlock when there is pending job — RPM resume in job run (69674c1c704c) not in 6.18; resume is in aie2_cmd_submit() |
|  | CVE-2026-43095 | `4e53116437e9` | mainline | ASoC: SDCA: Fix errors in IRQ cleanup — 6.18 has no caller of sdca_irq_populate() |
|  | CVE-2026-31710 | `c4d3fc5844d6` | mainline | smb: client: fix dir separator in SMB1 UNIX mounts — 6.18 backport of 4fc3a433c139 uses atomic_or, no sbflags write-back |
|  | CVE-2026-80657 | `506255d46bdb` | mainline | accel/amdxdna: Guard management mailbox channel cleanup against NULL pointer — 6.18 frees the channel through the NULL-safe aie2_destroy_mgmt_chann() |
|  | CVE-2026-53243 | `6d99479799c6` | mainline | rseq: Fix using an uninitialized stack variable in rseq_exit_user_update() — rseq_entry.h and the Fixes: commit 82f572449cfe not in 6.18 |
|  | CVE-2026-72203 | `76bc14c7097f` | mainline | ntfs: skip extent mft records in writeback to prevent deadlock — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-72200 | `ec4f061f2219` | mainline | ntfs: detect mapping-pairs LCN accumulator overflow — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-74342 | `6cccc49b027c` | mainline | kernfs: link kn to its parent before the LSM init hook — needs the per-sb xattr cache 12e9e3cd03b5, not in 6.18 |
|  | CVE-2026-72198 | `097cdfd0a55d` | mainline | ntfs: reject non-resident records for resident-only attributes — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | mainline | mm/khugepaged: write all dirty file folios when collapsing — fix already in 6.18.39 as 1c2672781b1b |
|  | CVE-2026-89862 | `0fb52cc63246` | mainline | scsi: qla2xxx: Fix BSG job leak on validate flash image error path — qla28xx_validate_flash_image() (d74181ca110e) not in 6.18 |
|  | CVE-2026-89611 | `a83e82b0ec3a` | mainline | ntfs: validate non-resident attribute offsets — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-89610 | `fea9e4488f38` | mainline | ntfs: verify run length exceeding volume boundary — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-98144 | `7e33ba3a1d48` | mainline | accel/amdxdna: put the chained BO when its mapping fails — vmap failure branch (d76856beb4a4) not in 6.18; get_obj maps and drops ref itself |
|  | CVE-2026-89632 | `05f78e6cf34e` | mainline | smb: client: fix use-before-check of ReparseDataLength in reparse_buf_ptr() — 6.18 checks the length before it reads it |
|  | CVE-2026-89630 | `ba22f575de9d` | mainline | smb: client: restore the data_offset bound in is_valid_oplock_break() — 6.18 is_valid_oplock_break() still subtracts smb_buf_length; 83bfbd0bb902 only partly backported |
|  | CVE-2026-98250 | `f76017a7663c` | mainline | nfsd: fix handling of NFSEXP_PNFS in the netlink codepath — nfsd_nl_parse_one_export() (912fc994b920) not in 6.18; svc_export_parse() already checks NFSEXP_PNFS |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — active ns refcount (3a18f809184b) not in 6.18; put_nsproxy() is plain refcount |
|  | CVE-2026-98938 | `9a7931e847f3` | mainline | rust: irq: pass RegistrationInner as cookie to request_irq — fix already in 6.18.y as 8f317daa50fe |

### Not affected per CVE record (stable queued the fix) (4)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
| does not build | CVE-2026-98310 | `985862be16c7` | stable-queue | drm/xe/shrinker: Take a runtime PM ref before shrinking non-system memory |
|  | CVE-2026-143039 | `adeb82ac4555` | stable-queue | smb: client: let umount -f abort retried reads and writes |
|  | CVE-2026-143033 | `bb203c9af62a` | stable-queue | smb: client: don't retry failed writes forever regardless of mount options |
|  | CVE-2026-143034 | `274dec866f08` | stable-queue | smb: client: don't give up writeback on the first replayable error |

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 6.12 (base 6.12.120, `fa3ff5a9ce6f`)

Already in tree: 132 · Other architectures (not built): 11 · cve/ backports no longer needed: 8

### Included (208)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-98570 | `87cd6b717e40` | stable-queue | net: ipv6: keep room for the mac header in dst_dev_overhead() |
|  | CVE-2026-143168 | `b3e3a760eb68` | stable-queue | mm/page_alloc: snapshot the preferred zone against shrink rebuilds |
|  | CVE-2026-143175 | `ee8323fdc827` | stable-queue | pidfd: restrict task access ioctls to the caller's pid namespace |
|  | CVE-2026-143159 | `e227b5115828` | stable-queue | net/smc: fix link group ownership in handshake abort |
|  | CVE-2026-143163 | `9a24799e219b` | stable-queue | net/mlx5e: Fix queue stats access to queues without stats |
|  | CVE-2026-143152 | `1c46780dec48` | stable-queue | tcp: do not coalesce segments after FIN |
|  | CVE-2026-143136 | `98d949a15ff9` | stable-queue | net: gro: invalidate frag0 after a pull |
|  | CVE-2026-143063 | `4af2b71495a3` | stable-queue | wifi: mac80211: fix use-after-free on TTLM disconnect |
|  | CVE-2026-143029 | `648320de920b` | stable-queue | dm: fix infinite loop in dm_blk_do_report_zones() |
|  | CVE-2026-142958 | `b8ed91659065` | stable-queue | iio: proximity: sx9500: ignore event config writes that don't change state |
|  | CVE-2026-143179 | `c931c51681e3` | stable-queue | mmc: omap: synchronize clock timer before disabling fclk |
|  | CVE-2026-143097 | `c22052a01269` | stable-queue | tpm: flush timeout work outside buffer_mutex to avoid deadlock |
|  | CVE-2026-143095 | `7b9e6f7bc13c` | stable-queue | spi: tegra210-quad: Track DMA mapping state |
|  | CVE-2026-98834 | `26300879cd8e` | stable-queue | mtd: core: avoid double-free of OTP NVMEM device |
|  | CVE-2026-93044 | `34746b5a84ec` | stable-queue | bpf: Disallow interpreter fallback for arena-related insns |
|  | CVE-2026-93270 | `7a0855e73757` | stable-queue | bpf: Disallow interpreter fallback for BPF_ADDR_PERCPU insn |
|  | CVE-2026-143156 | `1fa415883c37` | stable-queue | xprtrdma: serialize unmap_sync with xprt_disconnect |
|  | CVE-2026-143128 | `c164a431a646` | stable-queue | net: wait for in-flight device unregistrations before netns dismantle |
|  | CVE-2026-143075 | `9b6e9d6a1109` | stable-queue | tracing/probes: Fix BTF bitfield parsing and out-of-bounds buffer write |
|  | CVE-2026-143120 | `868c886f45f7` | stable-queue | Bluetooth: btusb: fix use-after-free in force_poll_sync |
|  | CVE-2026-143073 | `989f47c56e48` | stable-queue | wifi: mac80211_hwsim: ignore non-generic netlink releases |
|  | CVE-2026-143170 | `7d9c29ed8fee` | stable-queue | mm/page_alloc: don't undo another isolation in alloc_contig_range |
|  | CVE-2026-143035 | `ffb59029c0d5` | stable-queue | smb: client: validate descriptor headers before query result allocation |
|  | CVE-2026-143028 | `c834161ded1a` | stable-queue | dm: fix use-after-free when dm_get_device() widens the open mode |
|  | CVE-2026-142957 | `36eeb26031e9` | stable-queue | iio: temperature: hid-sensor-temperature: Use per-instance callbacks |
|  | CVE-2026-143042 | `f02d249e9756` | stable-queue | smb: client: hold server ref while queueing reconnect work |
|  | CVE-2026-143032 | `0e85145af984` | stable-queue | smb: client: don't write back through O_DIRECT handles |
|  | CVE-2026-142999 | `84da8238f7bd` | stable-queue | serial: core: respect runtime PM when sending x_char |
|  | CVE-2026-142961 | `bbe4f3f668ba` | stable-queue | iio: humidity: hid-sensor-humidity: Use per-instance callbacks |
|  | CVE-2026-89935 | `d378fceaafd7` | stable-queue | iio: light: apds9306: fix PM reference leak in apds9306_read_data() |
|  | CVE-2026-63805 | `4e67f504ee9d` | stable-queue | crypto: nx - fix nx_crypto_ctx_exit argument |
|  | CVE-2026-98427 | `7f4a5ec6258f` | stable-queue | net/sched: codel: bound the dropping loop per dequeue call |
|  | CVE-2026-98598 | `0346ec2f080b` | stable-queue | ipv6: Prevent rt6_insert_exception() for dying fib6_info. |
|  | CVE-2025-71117 | `935a20d1bebf` | stable-queue | block: Remove queue freezing from several sysfs store callbacks |
|  | CVE-2025-71302 | `efe24898485c` | mainline | drm/panthor: fix for dma-fence safe access rules |
|  | CVE-2026-43369 | `062ea905fff7` | mainline | drm/amd: Fix NULL pointer dereference in device cleanup |
|  | CVE-2026-98376 | `593980175389` | mainline | bpf: Use array_map_meta_equal for percpu array inner map replacement |
|  | CVE-2026-80544 | `0864a163783b` | mainline | s390/zcrypt: Improve EP11 CPRB domain handling with ASN.1 parsing |
|  | CVE-2026-80545 | `17ac0bc866fc` | mainline | s390/zcrypt: Improve EP11 CPRB length and overflow checks |
|  | CVE-2026-80546 | `35ac6754ba6d` | mainline | s390/zcrypt: Improve CCA CPRB length and overflow checks |
|  | CVE-2026-80543 | `eb3632544724` | mainline | s390/zcrypt: Pad trailing CCA or EP11 message with zeros |
|  | CVE-2026-90306 | `8ed9bff906cf` | mainline | ARM: 9481/2: breakpoint: CFI breakpoints only on demand |
|  | CVE-2026-80579 | `95e647d2a530` | mainline | fbdev: clear fb_info->mode before deleting a videomode |
|  | CVE-2026-80580 | `d15d51fb26e8` | mainline | fbdev: bound mode sysfs output to the sysfs buffer |
|  | CVE-2026-139055 | `242757d109bd` | mainline | ARM: imx: Fix suspend/resume crash with Clang CFI |
|  | CVE-2026-98364 | `9fa903b24b1f` | mainline | xfrm: hold net_device reference under RCU in bundle creation |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-98393 | `b83641e0ab8b` | mainline | net: ipv4: Fix UDP length overflow with PMTU discover and big MTU |
|  | CVE-2026-98332 | `6f0a100df853` | mainline | wifi: mac80211: only operate on TDLS peers in the TDLS code |
|  | CVE-2026-98321 | `cbdd39ce4253` | mainline | netfilter: nf_nat: unregister and release hooks on error |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98285 | `2842ce397dd0` | mainline | net: bridge: vlan: fix bugs caused by switchdev deletion errors |
|  | CVE-2026-98824 | `6bdcdb31318c` | mainline | wifi: mac80211: validate TX status rate metadata |
|  | CVE-2026-98740 | `b62a264163ca` | mainline | EDAC/altera: Drop __init from ECC setup paths for re-probe safety |
|  | CVE-2026-98932 | `eef3b67f9c67` | mainline | EDAC/altera: Fix use-after-free in error paths |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-98966 | `184b5ddf82d4` | mainline | bonding: fix the program leak when XDP is replaced |
|  | CVE-2026-99380 | `83d0d5e0ca22` | mainline | smb: client: validate NT transaction response layout and offsets |
|  | CVE-2026-46279 | `6b1842775a46` | stable-list | mm/alloc_tag: clear codetag for pages allocated before |
|  | CVE-2026-52953 | `a6dea58d8625` | stable-list | iommu/vt-d: Fix oops due to out of scope access |
|  | CVE-2026-52960 | `544576f0f05c` | mainline | ceph: put folios not suitable for writeback |
|  | CVE-2026-74638 | `4da94744707b` | mainline | drm/v3d: Serialize the scheduler timeout handlers |
|  | CVE-2026-80670 | `5484b43a0ec8` | stable-list | perf tools: Use perf_env__get_cpu_topology() in machine__resolve() |
|  | CVE-2026-98444 | `ffb48dccce19` | mainline | xfs: drop dquot flush lock when we can't find a buffer to flush |
|  | CVE-2026-98924 | `3bc4e4410830` | claude | vfs: Remove unnecessary list_for_each_entry_safe() from evict_inodes() |
|  | CVE-2026-98924 | `7459c0218742` | stable-list | fs: avoid repeated scans in evict_inodes() |
|  | CVE-2026-99472 | `da260bcb56fe` | stable-list | KVM: pfncache: use a dedicated invalidation sequence for cache refresh |
|  | CVE-2025-40025 | `c18ecd99e0c7` | claude | f2fs: fix to do sanity check on node footer for non inode dnode |
|  | CVE-2025-68304 | `79a2d4678ba9` | claude | Bluetooth: hci_core: lookup hci_conn on RX path on protocol side |
|  | CVE-2026-23102 | `d2907cbe9ea0` | claude | arm64/fpsimd: signal: Fix restoration of SVE context |
|  | CVE-2026-31537 | `34abd408c8ba` | claude | smb: server: make use of smbdirect_socket.send_io.bcredits |
|  | CVE-2026-31537 | `84ff995ae826` | claude | smb: server: avoid double-free in smb_direct_free_sendmsg |
|  | CVE-2026-23348 | `—` | claude | cxl: Move devm_cxl_add_nvdimm_bridge() to cxl_pmem.ko |
|  | CVE-2026-23348 | `96a1fd0d84b1` | claude | cxl: Fix race of nvdimm_bus object when creating nvdimm objects |
|  | CVE-2026-23348 | `—` | claude | cxl/acpi: Fix CXL_ACPI and CXL_PMEM Kconfig tristate mismatch |
|  | CVE-2026-23348 | `—` | claude | cxl: Adjust the startup priority of cxl_pmem to be higher than that of cxl_acpi |
|  | CVE-2026-43367 | `72ecb1dae727` | claude | drm/amd: Fix a few more NULL pointer dereference in device cleanup |
|  | CVE-2026-53106 | `350de5b8a9be` | claude | bpf: Do not allow deleting local storage in NMI |
|  | CVE-2026-31777 | `277c6960d4dd` | claude | ALSA: ctxfi: Check the error for index mapping |
|  | CVE-2026-43326 | `415cb193bb97` | claude | sched_ext: Fix SCX_KICK_WAIT deadlock by deferring wait to balance callback |
|  | CVE-2026-31692 | `7b735ef81286` | claude | rtnetlink: add missing netlink_ns_capable() check for peer netns |
|  | CVE-2026-46017 | `3bac01168982` | claude | mm: fix deferred split queue races during migration |
|  | CVE-2026-31591 | `cb923ee6a80f` | claude | KVM: SEV: Lock all vCPUs when synchronzing VMSAs for SNP launch finish |
|  | CVE-2026-23265 | `50ac3ecd8e05` | claude | f2fs: fix to do sanity check on node footer in {read,write}_end_io |
|  | CVE-2026-23265 | `7b9161a605e9` | claude | f2fs: fix to avoid uninit-value access in |
|  | CVE-2026-63858 | `10f79dbd7719` | claude | netfilter: nf_tables: add hook transactions for device deletions |
|  | CVE-2026-46153 | `fc69decc811b` | claude | 8021q: use RCU for egress QoS mappings |
|  | CVE-2026-46153 | `7dddc74af369` | claude | 8021q: delete cleared egress QoS mappings |
|  | CVE-2026-64520 | `—` | claude | firmware: arm_ffa: Fix big-endian support in __ffa_partition_info_regs_get() |
|  | CVE-2026-64520 | `3974ea193840` | claude | firmware: arm_ffa: Bound PARTITION_INFO_GET_REGS copies |
|  | CVE-2026-80872 | `—` | claude | firmware_loader: Add cancel helper for async requests |
|  | CVE-2026-80872 | `5367e2ad14f0` | claude | ALSA: hda/tas2781: Cancel async firmware request at unbind |
|  | CVE-2026-64078 | `527d6931473b` | claude | netfilter: x_tables: add and use xt_unregister_table_pre_exit |
|  | CVE-2026-64078 | `b4597d5fd7d2` | claude | netfilter: x_tables: add and use xtables_unregister_table_exit |
|  | CVE-2026-97499 | `f37bc31447c0` | claude | coresight: perf: Retrieve path and source from event data |
|  | CVE-2026-98914 | `27ef1795bc4e` | mainline | drm/amdgpu: cap ATOM command table nesting depth |
|  | CVE-2026-98875 | `604d0efb17cc` | claude | drm/nouveau/gsp: add SEC2 to GA100 chip table |
|  | CVE-2026-63941 | `837263307489` | claude | KVM: arm64: Correctly cap ZCR_EL2 provided by a guest hypervisor |
|  | CVE-2026-74354 | `80b89d0226a0` | claude | bpf: Take mmap_lock in zap_pages() |
|  | CVE-2026-72454 | `650716f23eac` | claude | i3c: mipi-i3c-hci: Fix race in i3c_hci_addr_to_dev() |
|  | CVE-2026-64066 | `8a8c0cfdf465` | claude | netfs: Fix netfs_read_to_pagecache() to pause on subreq failure |
|  | CVE-2026-64067 | `b5782e2d462c` | claude | netfs: Fix missing barriers when accessing stream->subrequests locklessly |
|  | CVE-2026-72355 | `5c6ce05e4065` | claude | netfs: Fix barriering when walking subrequest list |
|  | CVE-2026-63819 | `8712353ed80f` | claude | f2fs: fix to do sanity check on f2fs_get_node_folio_ra() |
|  | CVE-2026-93154 | `097f50384e18` | claude | RDMA/irdma: Deduplicate the irdma_del_memlist logic |
|  | CVE-2026-93154 | `a7d0a6b58256` | claude | RDMA/irdma: Add a refcount to track user ring MR associations |
|  | CVE-2026-93154 | `971e99623ed7` | claude | RDMA/irdma: Add irdma_cq fields to track pbl allocations |
|  | CVE-2026-93154 | `f67d8a08f60c` | claude | RDMA/irdma: Add refcounting to user ring MRs |
|  | CVE-2026-89722 | `dc76258d0132` | claude | PCI/sysfs: Fix out-of-bounds read in pci_write_legacy_io() |
|  | CVE-2026-93135 | `9a6df65d5c6a` | claude | bpf: Introduce jit_required flag and remove bpf_prog_has_kfunc_call() |
|  | CVE-2026-93135 | `f1c27922576e` | claude | bpf: Reject programs with inlined helpers if JIT is not available |
|  | CVE-2026-93099 | `2566b5cd6a27` | claude | fs/resctrl: Fix UAF from worker threads when domains are removed |
|  | CVE-2026-98926 | `8fa813b7fd1e` | claude | drm/amd/display: Remove sink usage from DPMS |
|  | CVE-2026-68382 | `—` | claude | drm/xe/migrate: Switch from drm to dev managed actions |
|  | CVE-2026-68382 | `9b7e60184f4b` | claude | drm/xe/guc: Hold device ref until queue teardown completes |
|  | CVE-2026-98815 | `—` | claude | nvme: add nvme_get_ns_head() |
|  | CVE-2026-98815 | `9952f3882ecb` | claude | nvme: fix cdev lifetime |
|  | CVE-2026-93047 | `fa98563ab00d` | claude | drm/v3d: Associate BOs with every job that accesses them |
|  | CVE-2026-92518 | `52fb1756ea1d` | claude | riscv, bpf: Fix kernel stack corruption in tailcall with CFI |
|  | CVE-2026-92500 | `7edbb323bab2` | claude | ext4: use fsdata to track inline data write state and fix race |
|  | CVE-2026-74560 | `a3c8382ebce4` | claude | xsk: fix buffer leak in xsk_drop_skb() for AF_XDP multi-buffer Tx |
|  | CVE-2026-90379 | `915672c5ae32` | claude | wifi: mt76: mt7921: Add PCIe AER handler support to prevent system crash |
|  | CVE-2026-93276 | `49c9b71b4508` | claude | phy: renesas: phy-rcar-gen3-usb2: Fix devm action registration for disabled VBUS regulator |
|  | CVE-2026-90261 | `ecc05eda9a34` | claude | btrfs: zoned: flush active metadata block group at btree_writepages() start |
|  | CVE-2026-80785 | `061db6b7a910` | claude | fbdev: serialize mode sysfs access with lock_fb_info() |
|  | CVE-2026-89637 | `730d0bb19507` | claude | smb: client: fix UAF and buffer leak in cifs_check_trans2() for malformed secondary T2 |
|  | CVE-2026-90317 | `180c7000712d` | claude | bpf: Invalidate RCU pointers after final spin unlock |
|  | CVE-2026-90315 | `747b9bbbbdfd` | claude | PCI/sysfs: Add lockdown checks to legacy I/O and memory handlers |
|  | CVE-2026-98087 | `dae5c0292080` | claude | sched/rt,dl: Skip migrate-disabled tasks when picking a push candidate |
|  | CVE-2026-97565 | `e6142a8bfc23` | claude | smb: client: reject short READ responses in CIFSSMBRead() |
|  | CVE-2026-98341 | `dab68a74e90b` | claude | wifi: cfg80211: don't free driver-owned scan requests |
|  | CVE-2026-98338 | `708f9d43d6a2` | claude | wifi: cfg80211: ibss: ref BSS entry for joined event |
|  | CVE-2026-98333 | `78183e833195` | claude | wifi: mac80211: reset the LED state when ifup fails |
|  | CVE-2026-98330 | `4635b1a1c1d6` | claude | wifi: cfg80211: get the wiphy out of a dying network namespace |
|  | CVE-2026-98180 | `ecec875a6c33` | claude | dma-fence: Add helpers for accessing driver and timeline name |
|  | CVE-2026-98180 | `68ff0e07f9b3` | claude | sync_file: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `5cc809d62b8c` | claude | drm/i915: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `ad10976d6cf0` | claude | sync_file: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `4d2f8bc628ce` | claude | drm/i915: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `506aa8b02a8d` | claude | dma-fence: Add safe access helpers and document the rules |
|  | CVE-2026-98180 | `033559473dd3` | claude | dma-fence: Fix safe access wrapper to call timeline name |
|  | CVE-2026-98317 | `6d79b223ec44` | claude | neighbour: Enforce min/max to NDTPA_INTERVAL_PROBE_TIME_MS. |
|  | CVE-2026-98313 | `e249a6e2a130` | claude | drm/msm/dp: skip PUSH_IDLE when the link was never enabled |
|  | CVE-2026-98294 | `4e93c65f8782` | claude | Bluetooth: hci_qca: Do not write to the serial port after it is closed |
|  | CVE-2026-98289 | `4a4263dfeaba` | claude | af_unix: Unify scc_index when finalising SCC in __unix_walk_scc(). |
|  | CVE-2026-98286 | `c391a40f7188` | claude | drop_monitor: use timer_shutdown_sync() to prevent timer rearming during teardown |
|  | CVE-2026-98284 | `ceac0de741bf` | claude | netlink: do not free nlk->groups while lockless readers can use it |
|  | CVE-2026-98279 | `76bf149cd029` | claude | btrfs: handle lack of space when cleaning up verity items |
|  | CVE-2026-98277 | `490599ab2313` | claude | eth: fbnic: ring the doorbell if a burst ends in a drop |
|  | CVE-2026-98273 | `a5f7a5bb3b7f` | claude | x86/kprobes: Fix crash when probing CS CALL instructions |
|  | CVE-2026-98628 | `261b61d3735b` | claude | bpf: Make post-verification instruction rewrites killable |
|  | CVE-2026-98829 | `5e4f3509793b` | claude | wifi: mac80211: drop oversized fragments to avoid extra_len overflow |
|  | CVE-2026-98599 | `79a9172f3ab4` | claude | bpf: Reject non-negative offsets in stack_slot_obj_get_spi() |
|  | CVE-2026-98589 | `a6c1edfbe240` | claude | bpf: Reject pkt arguments in mutating subprogs |
|  | CVE-2026-97563 | `5be5bdda5863` | claude | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-98424 | `a41bd1938a9b` | claude | wifi: cfg80211: undo netns switch if renaming the wiphy fails |
|  | CVE-2026-98747 | `499485a67fba` | claude | serial: core: fix NULL pointer dereference in serial_core_unregister_port() |
|  | CVE-2026-98820 | `ab6c756f28c7` | claude | blk-mq: set RQF_USE_SCHED when the operation is known |
|  | CVE-2026-98929 | `c2de369c5c5b` | claude | macsec: initialize SecY before registering the netdevice |
|  | CVE-2026-98558 | `06e3f54e8b22` | claude | net: flush skb_defer_nodes in dev_cpu_dead() |
|  | CVE-2026-98556 | `296c83b5ccc8` | claude | gve: DQO: reject TSO packets with an out of range MSS |
|  | CVE-2026-98816 | `ad139384ecdd` | claude | bpf: Fix overflow of jump offset in constant blinding |
|  | CVE-2026-98814 | `72ece656abd4` | claude | nvme: fix command effects log lifetime for multipath heads |
|  | CVE-2026-98471 | `93de2a6a4b91` | claude | KVM: SEV: Do cache maintenance on the source VM during intra-host migration |
|  | CVE-2026-98803 | `88095728511e` | claude | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-98795 | `0d2c49915bc3` | claude | net: sparx5: skip ptp deinit if init was skipped |
|  | CVE-2026-98972 | `e06b678e3b4e` | claude | cgroup/cpuset: Don't access cpuset_cgrp_subsys.root in is_in_v2_mode() |
|  | CVE-2026-98789 | `fbd97dd1d3ce` | claude | bpf: Fix objects stuck in free_by_rcu_ttrace |
|  | CVE-2026-98999 | `cf238c067eaa` | claude | drm/xe: Fix stale pinned_link entry when fb-pin performs the final unpin |
|  | CVE-2026-98958 | `752770d7a58c` | claude | wifi: mt76: account non-AQL frames per peer rather than per link |
|  | CVE-2026-98954 | `44378d02c5aa` | claude | net: always dissect GSO packets in __virtio_net_hdr_to_skb() |
|  | CVE-2026-98951 | `59052a88ba5f` | claude | riscv: ptrace: Zero-initialize regset buffers before copyin |
|  | CVE-2026-98946 | `—` | claude | drm/vc4: Use devm_request_irq() for automatic cleanup |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | claude | drm/vc4: Disable the V3D interrupt across runtime suspend |
|  | CVE-2026-99209 | `448e76cbdc66` | claude | drm/xe: skip eviction of a BO with no resource |
|  | CVE-2026-99208 | `fd8662823caa` | claude | drm/xe/oa: Zero OA buffer at allocation |
|  | CVE-2026-99189 | `38d44f78f041` | claude | gpio: mxc: fix race between chained IRQ handler install and probe completion |
|  | CVE-2026-99151 | `55a67aa89342` | claude | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions |
|  | CVE-2026-98718 | `973ea70393e8` | claude | KVM: SEV: Do cache maintenance on the source VM *before* clearing SEV state |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-64160 | `8cf8b5ae8e09` | claude | cifs: Fix undefined variables |
|  | CVE-2026-98125 | `01261a6fa48b` | claude | smb/client: fix stale page cache in insert/collapse range |
|  | CVE-2026-98420 | `d7fd1f98607f` | claude | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-98115 | `d12168084c8c` | claude | ksmbd: safely drain sessions during logoff |
|  | CVE-2026-98115 | `636abbe7a66d` | claude | ksmbd: fix sparc build with atomic work state |
|  | CVE-2026-43188 | `707104682e3c` | claude | ceph: do not propagate page array emplacement errors as batch errors |
|  | CVE-2026-53107 | `a57f35fc19ad` | claude | wifi: libertas: use USB anchors for tracking in-flight URBs |
|  | CVE-2026-53107 | `7c5c2b661bdb` | claude | wifi: libertas: don't kill URBs in interrupt context |
|  | CVE-2026-72345 | `0f0e4ae6975c` | claude | net/mlx5: LAG, Fix off-by-one in single-FDB error rollback |
|  | CVE-2026-90129 | `—` | claude | virtio_balloon: factor out virtballoon_quiesce() |
|  | CVE-2026-90129 | `7e17eef04600` | claude | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-98431 | `a44a3f175eae` | claude | RDMA/uverbs: Fix mmap_lock/disassociation_lock circular dependency |
|  | CVE-2026-98813 | `ab39974240a0` | claude | bpf: Hold map BTF for the memory allocator destructor record |
|  | CVE-2026-99586 | `84c6089a365f` | claude | iommu/arm-smmu-v3: Handle ARM erratum for CONT under invalidation with SVA |
|  | CVE-2026-99664 | `79cb51d538ab` | claude | mm/gup: recheck the PUD under PTL in follow_pud_mask() |
|  | CVE-2026-99369 | `bbfa823f624d` | claude | NFSD: Destroy a recalled delegation the client does not hold |
|  | CVE-2026-99381 | `531aa4239b0d` | claude | smb: client: reject short or out-of-range FIND response parameters |
|  | CVE-2026-99792 | `2ff3730998b0` | claude | smb/server: prevent file publication after tree disconnect |
|  | CVE-2026-98304 | `23ca4ddc4fce` | claude | net: bcmgenet: restore the hardware filters on open |
|  | CVE-2026-92493 | `8d31bb145164` | claude | cpufreq: amd-pstate-ut: Skip tests when amd-pstate driver is not active |
|  | CVE-2026-98799 | `17637e1a581a` | claude | bpf: Skip detached progs in trampoline images that are still in use |
|  | CVE-2026-99215 | `—` | claude | power: supply: Use power_supply_external_power_changed() in __power_supply_changed_work() |
|  | CVE-2026-99215 | `5b4bd13e0552` | claude | power: supply: core: prevent unregistering a power supply while a callback runs |
|  | CVE-2026-99493 | `7b88e8b6d714` | claude | s390/zcrypt: Guard domain index uses against speculative bypass |
|  | CVE-2026-99522 | `8a8088b899e4` | claude | RDMA/irdma: avoid use-after-free in icrdma_remove |
|  | CVE-2026-99652 | `d03df42ddae1` | claude | mm: fix deadlock of mremap() against UFFDIO_MOVE |
|  | CVE-2026-90040 | `309d28576f0a` | claude | KVM: SVM: Fix SNP AP destroy race with VMRUN |
|  | CVE-2026-90040 | `d1a3c2162334` | claude | KVM: SEV: Forcefully invalidate SNP VMSA if its backing gmem page is zapped |

### Needs a backport (137)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
| does not build | CVE-2026-90129 | `7e17eef04600` | stable-queue | virtio_balloon: quiesce balloon work before device shutdown |
| does not build | CVE-2026-143150 | `62754aad50d0` | stable-queue | tcp: fix request_sock use-after-free during Fast Open accept() |
|  | CVE-2026-143176 | `94defd41d80f` | stable-queue | errseq: don't let errseq_check_and_advance() hide later errors |
|  | CVE-2026-143153 | `2b9fd1a0abf0` | stable-queue | tcp: free saved_syn after an RCU grace period |
| does not build | CVE-2026-143135 | `82052e5b5ec3` | stable-queue | netfilter: nf_dup: preserve guard across NFQUEUE reinjection |
|  | CVE-2026-143052 | `7031366be218` | stable-queue | ovl: do not read the flags of a put upper dentry in lookup |
|  | CVE-2026-143051 | `f1b7e5534854` | stable-queue | ovl: fix leak of lowerdata redirect on ovl_get_inode() failure |
|  | CVE-2025-38311 | `120f28a6f314` | mainline | iavf: get rid of the crit lock |
|  | CVE-2025-40146 | `b86433721f46` | mainline | blk-mq: fix potential deadlock while nr_requests grown |
|  | CVE-2025-71315 | `02e2681ffe1a` | mainline | drm/vkms: Convert to DRM's vblank timer |
|  | CVE-2026-43029 | `5dd8025a49c2` | mainline | mptcp: fix soft lockup in mptcp_recvmsg() |
|  | CVE-2026-72210 | `18760a74ef7c` | mainline | ntfs: fix off-by-one in mapping pairs decoding bounds checks |
|  | CVE-2026-74337 | `89edbdfc5d03` | mainline | bpf: Fix NMI/tracepoint re-entry deadlock on lru locks |
|  | CVE-2026-80899 | `c37460cd9b2f` | mainline | erofs: remove fscache backend entirely |
|  | CVE-2026-139079 | `33154da9f780` | mainline | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-90401 | `3fe5b7c9fb72` | mainline | md: remove REQ_NOWAIT support from raid1/10/456 |
|  | CVE-2026-139080 | `415ad9147484` | mainline | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-139555 | `98421ba5925f` | mainline | soundwire: debugfs: replace writable string helper |
|  | CVE-2026-139738 | `4de5a8a0eddd` | mainline | wifi: ath12k: fix DMA unwind for ext MSDU descriptor retry |
|  | CVE-2026-142930 | `6c40719489c8` | mainline | wifi: ath12k: fix stale skb pointers after aligned TX payload shift |
|  | CVE-2026-138944 | `953439251b59` | mainline | media: venus: Fix iova allocation from restrict region |
| does not build | CVE-2026-90098 | `b62793a7baee` | mainline | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-139706 | `4cf50332b538` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when signing |
|  | CVE-2026-142928 | `364e520095b2` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when verifying |
| does not build | CVE-2026-139085 | `79ff49a72c06` | mainline | Bluetooth: L2CAP: fix race condition in l2cap_sock_shutdown() |
|  | CVE-2026-139082 | `32d86e048d8e` | mainline | Bluetooth: L2CAP: hold conn->lock for __l2cap_ecred_conn_rsp_defer |
|  | CVE-2026-143242 | `8ca411c7ad2c` | mainline | btrfs: zoned: fix possible UAF in wait_eb_writebacks() |
|  | CVE-2026-139615 | `258ba46543ab` | mainline | vfio: Reject a second cdev open before mutating shared device state |
|  | CVE-2026-138833 | `d350956d829f` | mainline | proc/task_mmu: handle special PMDs in clear_refs and pagemap |
|  | CVE-2026-142947 | `b25af6afd2f2` | mainline | cxl/core: Skip einj_inject creation when devm_add_action_or_reset() fails |
|  | CVE-2026-100007 | `5d0e57ea8e37` | mainline | ntfs: persist the dirty state after the final put_super() commits |
| does not build | CVE-2026-143329 | `cf0a5805d432` | mainline | vduse: avoid infinite loop when no affinity CPU is online |
|  | CVE-2026-139636 | `48c72318ef1e` | mainline | HID: Intel-thc-hid: Intel-quicki2c: Use hid_safe_input_report() |
| does not build | CVE-2026-138922 | `780cd10c8e78` | mainline | crypto: sa2ul - Fix HMAC key preparation |
|  | CVE-2026-139566 | `66444f06a9fe` | mainline | ice: rebuild ring stats arrays instead of reallocating them in place |
|  | CVE-2026-139565 | `f1c3b87896e6` | mainline | ice: size ring stats arrays from the final queue count |
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |
|  | CVE-2026-139550 | `d261a371e3b7` | mainline | fbnic: Rework the BMC state pulled from the capabilities message |
| does not build | CVE-2026-98802 | `8ae3f4067ba4` | mainline | seg6: ensure packet data is writable before modifying SRH and IPv6 DA |
|  | CVE-2026-139455 | `b72a03ebd958` | mainline | cxl/core: Hold the dport host lock across dport lookup and use |
|  | CVE-2026-139454 | `bcda00c78d07` | mainline | cxl/port: Attach endpoints to a dport under the lock that pins it |
|  | CVE-2026-139453 | `f3607b6952ca` | mainline | ALSA: hda: Stop unsol events and jack polling before codec unbind |
|  | CVE-2026-143299 | `e498eb93f961` | mainline | virtio_ring: use shadow flags when detaching split descriptors |
|  | CVE-2026-142815 | `c0632d2010ff` | mainline | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142814 | `14ad1f21fbf0` | mainline | ksmbd: retry break notifications on another connection |
|  | CVE-2026-139226 | `228e21764b38` | mainline | Drivers: hv: Run VMBus kexec cleanup from syscore shutdown |
|  | CVE-2026-139452 | `7a78c18bffc6` | mainline | ALSA: hda: Disable unsol event handling at error and shutdown paths |
|  | CVE-2026-100053 | `c8b349f9daf6` | mainline | ublk: let STOP_DEV cancel the server's commands before its release |
|  | CVE-2026-143302 | `1f5bc40e33d8` | mainline | vhost-scsi: do not count PI bytes in the data length |
|  | CVE-2026-100085 | `8276a44f0a0b` | mainline | serial: 8250_omap: set priv->line before enabling the IRQ |
|  | CVE-2026-139403 | `e1d2d60b1f50` | mainline | hisi_acc_vfio_pci: fix NULL dereference in reset_prepare on PF passthrough |
|  | CVE-2026-139402 | `a80597900b8a` | mainline | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-143251 | `db58638d5d05` | mainline | drm/xe: Prevent VF memory IRQ from accessing a torn-down engine |
|  | CVE-2026-143250 | `78945c8c44bb` | mainline | drm/xe/guc: Protect timeout handling from device unplug |
|  | CVE-2026-139239 | `95811c873d1b` | mainline | ibmveth: do not close twice after a failed reopen |
|  | CVE-2026-142898 | `c9b95adc755f` | mainline | ibmveth: step past bad RX correlators instead of spinning or oopsing |
|  | CVE-2026-139237 | `fd052c6823b3` | mainline | ibmveth: release the pool kobjects when probe fails |
|  | CVE-2026-139235 | `9486c89a8e15` | mainline | ibmveth: check headers in the RX large send and checksum helpers |
|  | CVE-2026-99873 | `1233dd17f99c` | mainline | drm/amdkfd: tear down KFD processes before early fini_sw on disconnect |
|  | CVE-2026-142876 | `623507b8f4fe` | mainline | drm/amdgpu/userq: wait for GPU reset before mapping or unmapping queues |
|  | CVE-2026-99447 | `0b591332a2bd` | mainline | spi: spi-pci1xxxx: quiesce DMA engines on transfer timeout |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | mainline | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-139321 | `c6dc0a288d4e` | mainline | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-139310 | `070a96b2a98f` | mainline | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-139304 | `3e6d7522af2c` | mainline | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-139299 | `5bdd61e98da5` | mainline | bpf: Free what map_free() unlinks for sleepable readers |
|  | CVE-2026-139296 | `f693030a187b` | mainline | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-99975 | `10463bcd4349` | mainline | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-139270 | `db27a748a399` | mainline | cgroup/cpuset: Properly disabling partition when partition state switching fails |
|  | CVE-2026-99934 | `085bb18a0b91` | mainline | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-143268 | `1cec19d70bc2` | mainline | netfilter: nft_set_rbtree: check catchall_sync return before queue_done |
|  | CVE-2026-99906 | `68c11eed4f80` | mainline | KVM: arm64: Sanitise ID_AA64MMFR3_EL1.S1P[IO]E |
|  | CVE-2026-143316 | `5d005ded2cb1` | mainline | Bluetooth: L2CAP: Hold incoming data until encryption key size is known |
|  | CVE-2026-143377 | `1cd28b5354ab` | mainline | bpf: Drop percpu_counter from the htab element count |
|  | CVE-2026-139188 | `c6648c9f3b51` | mainline | net: harden qdisc_pkt_len_segs_init() against malicious GSO packets |
|  | CVE-2026-143297 | `3a9892bca4dd` | mainline | blk-mq: reset queue state on scheduler teardown |
|  | CVE-2026-99860 | `6fb4e32f2ce3` | mainline | inet: frags: prevent acceptance of partially authenticated reassembly |
|  | CVE-2026-139204 | `d09c2aa3109f` | mainline | bpf: Track borrowed iterator results by default |
|  | CVE-2026-143259 | `0c93e25ef11a` | mainline | sched/deadline: Fix this_bw on class change of a dying task |
|  | CVE-2026-139193 | `69a75e4f3776` | mainline | cgroup/cpuset: Properly compute effective xcpus in update_parent_effective_cpumask() |
|  | CVE-2026-139192 | `d3873b45bea4` | mainline | cgroup/cpuset: Fix incorrect effective_cpus bug in update_cpumasks_hier() |
|  | CVE-2026-143094 | `d04ad85dd801` | mainline | spi: tegra210-quad: Unmap DMA buffers on transfer timeout |
|  | CVE-2026-143291 | `f5128a767261` | mainline | can: dev: can_tdc_fill_info(): don't read automatic TDCV if interface is down |
|  | CVE-2026-143346 | `26219e9402c2` | mainline | net: stmmac: take ownership of saved RX state at poll entry |
|  | CVE-2026-143344 | `52ffd771e002` | mainline | net: stmmac: drop multi-buffer frames in XDP mode |
|  | CVE-2026-143342 | `68bdbffcae08` | mainline | net: stmmac: fix VLAN tag stripping on short and non-linear RX frames |
|  | CVE-2026-143341 | `363ff816277d` | mainline | net: stmmac: fix XDP RX buffer DMA sync length |
|  | CVE-2026-139165 | `a43e0718a4ab` | mainline | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-139104 | `db2c610df81e` | mainline | eth: bnxt: recycle agg buffers when Rx head buffer allocation fails |
|  | CVE-2026-139138 | `d5d859a6efff` | mainline | ice: use reference counting and SRCU for PTP port access |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-139120 | `4fcc499ea9bc` | mainline | blk-mq: set up a queue under tag_list_lock |
|  | CVE-2026-143288 | `bc2170d36586` | mainline | nvme-loop: delete the controller if a reset fails |
|  | CVE-2026-143286 | `41ad4af45ac9` | mainline | nvmet-auth: keep the old keys if the new ones fail |
|  | CVE-2026-143038 | `fb39fbd782bc` | mainline | smb: client: retry writeback on interrupts and allocation failures |
|  | CVE-2026-143312 | `ebc4f217c1fb` | mainline | Bluetooth: SMP: Protect link keys during LTK derivation |
|  | CVE-2026-143311 | `add463a65802` | mainline | Bluetooth: SMP: Protect LTK encryption with RCU |
|  | CVE-2026-143339 | `e9aeaa63fd94` | mainline | erofs: apply the stacked fs check to extra file-backed devices |
|  | CVE-2026-143289 | `787268686c64` | mainline | ipmr, ip6mr: queue netlink route queries out of band |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-143085 | `9ce6fca02867` | mainline | sched_ext: Fix stale pick when the donor changes during dispatch |
|  | CVE-2026-143278 | `a0fe1a3f390a` | mainline | ipv6: Flush rt->from in rt6_uncached_list_flush_dev(). |
| does not build | CVE-2026-143261 | `309f7a5585ae` | mainline | libfs: walk offset directories in offset order |
|  | CVE-2026-143271 | `a76ab5e733b4` | mainline | bonding: fix missing down path on speed/duplex failure after FAIL->UP |
|  | CVE-2026-143363 | `52498f14c2d2` | mainline | bpf: Don't let bpf_arena_free_pages() see a half-set user range |
|  | CVE-2026-143358 | `c1ca06e48e88` | mainline | bpf: Set a dst for test runs of lwt_in progs |
|  | CVE-2026-143353 | `95f1d5e4abb7` | mainline | bpf: Don't let lwt_in progs call into IPv6 when it is disabled |
|  | CVE-2026-143323 | `4c2e0751d5e6` | mainline | sched_ext: Reject scx_bpf_destroy_dsq() in tracing programs |
|  | CVE-2026-143324 | `92b5ce3ca5b7` | mainline | bpf: Don't move a MAP_FIXED address in arena_get_unmapped_area() |
|  | CVE-2026-143214 | `67869597fab0` | mainline | net: mana: fix XDP_REDIRECT of pre-allocated RX buffers |
|  | CVE-2026-143233 | `94ae1259175f` | mainline | xsk: fix list corruption in xsk_buff_add_frag() |
|  | CVE-2026-143232 | `a259b7ec09ef` | mainline | i40e: xsk: fix xsk_buff_add_frag() error handling in Rx |
|  | CVE-2026-143231 | `8b7bd01b9c56` | mainline | ice: xsk: fix leaking Rx buffers in multi-buffer path |
|  | CVE-2026-143230 | `5a9b5e315e10` | mainline | ice: xsk: do not free in-flight frags on XDP_TX completion |
|  | CVE-2026-143227 | `d5e7a86b7cd6` | mainline | ice: xsk: free stashed Rx frame when cleaning the ring |
|  | CVE-2026-143293 | `d53c1a12ff1c` | mainline | virtio_blk: freeze the virtqueue layout at probe time |
|  | CVE-2026-143279 | `e6f50e602e37` | mainline | cpufreq: Hold the policy write lock when changing boost state |
|  | CVE-2026-143166 | `d27d0039bc13` | mainline | btrfs: fix bio counter and bioc leak when async checksumming fails |
|  | CVE-2026-143223 | `d5f898d4c472` | mainline | af_unix: Convert unsigned long to u64 for GC. |
|  | CVE-2026-143225 | `45441a94d502` | mainline | net: raw: fix ICMP unreachable sent when receive queue is full |
|  | CVE-2026-143220 | `908561cc4b4d` | mainline | net/mlx5: Use only loaded devices for PTP clock operations |
|  | CVE-2026-143240 | `c2213d9b61c1` | mainline | tcp: rate limit receive queue collapsing |
|  | CVE-2026-143053 | `82028344caee` | mainline | gpiolib: synchronize updates of descriptor labels |
|  | CVE-2026-143208 | `5b310ae1eff7` | mainline | net/mlx5e: Fix ipsec core device access during profile changes |
|  | CVE-2026-143207 | `d9e4ac08ea89` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec policy creation |
|  | CVE-2026-143206 | `0d09de8e4f11` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec state creation |
|  | CVE-2026-143245 | `704251f9dad3` | mainline | ASoC: qcom: x1e80100: recreate the headset jack on card rebind |
|  | CVE-2026-143246 | `b2a161687acd` | mainline | gpiolib: fix GPIO descriptor leak in gpiod_get_array() |
|  | CVE-2026-143060 | `20bed0d6ff62` | mainline | ksmbd: evaluate the DACL in order for explicit access requests |
|  | CVE-2026-143400 | `29dfa436bc48` | mainline | virtio_net: check RX buffer length before DMA sync |
|  | CVE-2026-143188 | `201f0531e413` | mainline | tls: Break the connection after a burst of empty data records |
|  | CVE-2026-143187 | `db6a6c6863bd` | mainline | tls: Consume empty data records in tls_sw_splice_read() |
|  | CVE-2026-143194 | `700a332c3fe3` | mainline | sched_ext: Reject DSQ iterator kfuncs in tracing programs |
|  | CVE-2026-74314 | `a3a81d247651` | mainline | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-98288 | `15989abd74f1` | mainline | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-98800 | `0fb5751a6e41` | mainline | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |

### cve/ backport does not apply on this base (7)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-74314 | `a3a81d247651` | claude | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-90237 | `6031487d4e27` | claude | netfilter: nf_conntrack_helper: dynamically allocate struct nf_conntrack_helper |
|  | CVE-2026-90237 | `fe97fd540a03` | claude | netfilter: nf_conntrack_pptp: move GRE specific cleanup to GRE tracker |
|  | CVE-2026-90237 | `ac46f3f35b6e` | claude | netfilter: nf_conntrack_helper: add refcounting from datapath |
|  | CVE-2026-90237 | `3679da4ad8be` | claude | netfilter: nft_ct: move custom expectation support to helper |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |

### Not affected (reviewed) (64)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2024-58015 | `eb8c05347138` | mainline | wifi: ath12k: Fix for out-of bound access error — selfgen stats code from 44cfb7c58eb8 not in 6.12 |
|  | CVE-2025-21752 | `dc14ba10781b` | mainline | btrfs: don't use btrfs_set_item_key_safe on RAID stripe-extents — btrfs_partially_delete_raid_extent() from 6aea95ee3188 not in 6.12 |
| does not build | CVE-2025-38036 | `13265fe7426e` | mainline | drm/xe/vf: Perform early GT MMIO initialization to read GMDID — 58548b91101f missing; tile mmio set before read_gmdid() |
|  | CVE-2025-38017 | `d9ec73301099` | mainline | fs/eventpoll: fix endless busy loop after timeout has expired — 0a65bc27bd64 missing; no ep_schedule_timeout() in 6.12 |
|  | CVE-2025-39762 | `158b9201c17f` | mainline | drm/amd/display: add null check — no dc_get_host_router_index() or lowest_dpia_link_index in 6.12 |
|  | CVE-2025-38411 | `9df7b5ebead6` | mainline | netfs: Fix double put of request — netfs_collect_in_app() from 2b1424cd131c not in 6.12 |
|  | CVE-2025-40217 | `3c17001b21b9` | mainline | pidfs: validate extensible ioctls — no pidfs_ioctl_valid() or PIDFD_GET_INFO in 6.12 |
|  | CVE-2025-40247 | `830d68f2cb8a` | mainline | drm/msm: Fix pgtable prealloc error path — msm VM_BIND pgtable prealloc (e601ea31d66b) not in 6.12 |
|  | CVE-2025-71202 | `e37d5a2d60a3` | mainline | iommu/sva: invalidate stale IOTLB entries for kernel address space — SVA is off on x86 in 6.12 (c2c3f1a3fd74) |
|  | CVE-2026-43301 | `9cf4452e824c` | mainline | media: chips-media: wave5: Fix PM runtime usage count underflow — wave5 has no runtime PM in 6.12 (2092b3833487 missing) |
|  | CVE-2026-22983 | `7d11e047eda5` | mainline | net: do not write to msg_get_inq in callee — af_unix SO_INQ not in 6.12; io_uring sets msg_get_inq itself |
|  | CVE-2026-22995 | `f0d385f6689f` | mainline | ublk: fix use-after-free in ublk_partition_scan_work — ublk_partition_scan_work() from 7fc4da6a304b not in 6.12 |
|  | CVE-2026-23117 | `42fb5f3deb58` | mainline | ice: add missing ice_deinit_hw() in devlink reinit path — 1390b8b3d2be missing; ice_deinit_dev() still calls ice_deinit_hw() |
|  | CVE-2026-23152 | `1eab33aa63c9` | mainline | wifi: mac80211: correctly decode TTLM with default link map — 6.12 returns early on DEF_LINK_MAP before the bad read |
|  | CVE-2026-31536 | `9da82dc73cb0` | mainline | smb: server: let send_done handle a completion without IB_SEND_SIGNALED — batched sends have wr_cqe NULL; send_done() runs only for the last |
|  | CVE-2026-23341 | `8363c0286333` | mainline | accel/amdxdna: Fix crash when destroying a suspended hardware context — amdxdna driver not in 6.12 |
|  | CVE-2026-23288 | `1110a949675e` | mainline | accel/amdxdna: Fix out-of-bounds memset in command slot handling — drivers/accel/amdxdna not in 6.12 |
|  | CVE-2026-31437 | `e9075e420a1e` | mainline | netfs: Fix NULL pointer dereference in netfs_unbuffered_write() on retry — a0b4c7a49137 is absent; netfs_retry_write_stream() handles a NULL prepare_write. |
|  | CVE-2026-43070 | `a3125bc01884` | mainline | bpf: Reset register ID for BPF_END value tracking — scalar_byte_swap() from 9d2119984224 not in 6.12 |
|  | CVE-2026-43440 | `87c2302813ab` | mainline | net/mana: Null service_wq on setup error to prevent double destroy — no service_wq in mana_gd_setup() in 6.12 |
|  | CVE-2026-31435 | `7e57523490cd` | mainline | netfs: Fix read abandonment during retry — 6.12 abandon path walks a local list; no stale subreq |
|  | CVE-2026-31742 | `40014493cece` | mainline | vt: discard stale unicode buffer on alt screen exit after resize — alt-screen unicode save from 5eb608319bb5 not in 6.12 |
|  | CVE-2026-46314 | `fb44d589bf31` | mainline | drm/v3d: Reject empty multisync extension to prevent infinite loop — fixed in 6.12.91 by stable 2270513b5d47 |
|  | CVE-2026-46096 | `f0f75a3d98b7` | mainline | tpm2-sessions: Fix missing tpm_buf_destroy() in tpm2_read_public() — a3b7eb67225c (stable backport of bda1cbf73c6e) already destroys buf on every return path |
|  | CVE-2026-52994 | `1cb36e252211` | mainline | vsock/virtio: fix MSG_ZEROCOPY pinned-pages accounting — fixed by stable 293fe8f2d1b5; zerocopy sized from pkt_len |
|  | CVE-2026-46147 | `73b9c1e5da84` | mainline | KVM: arm64: Fix pin leak and publication ordering in __pkvm_init_vcpu() — index checked before pinning; vcpus[] only under vm_table_lock |
|  | CVE-2026-52966 | `dc366607c41c` | mainline | drm: Replace old pointer to new idr — no drm_gem_change_handle_ioctl() in 6.12 |
|  | CVE-2026-64212 | `d733ed481fd2` | mainline | wifi: iwlwifi: mld: don't dereference a pointer before NULL checking it — iwlwifi mld sub-driver not in 6.12 |
|  | CVE-2026-72042 | `6aa9e61c4646` | mainline | ipmi: Fix user refcount underflow in event delivery — b52da4054ee0 (introduced the extra kref_put) not in 6.12 |
|  | CVE-2026-64255 | `f056fc2b9274` | mainline | wifi: iwlwifi: mld: validate sta_mask before ffs() in BA session handlers — iwlwifi mld sub-driver (drivers/net/wireless/intel/iwlwifi/mld/) not in 6.12 |
|  | CVE-2026-63885 | `7164d78559b0` | mainline | drm/gem: fix race between change_handle and handle_delete — no GEM_CHANGE_HANDLE ioctl in 6.12 |
|  | CVE-2026-53243 | `6d99479799c6` | mainline | rseq: Fix using an uninitialized stack variable in rseq_exit_user_update() — rseq_entry.h and 82f572449cfe not in 6.12 |
|  | CVE-2026-46317 | `70543358fa08` | mainline | KVM: arm64: Reassign nested_mmus array behind mmu_lock — 6.12 has fixed-size nested_mmus array (ea242bdc29e8) |
|  | CVE-2026-72203 | `76bc14c7097f` | mainline | ntfs: skip extent mft records in writeback to prevent deadlock — classic fs/ntfs not in 6.12; removed in 6.9 |
|  | CVE-2026-72200 | `ec4f061f2219` | mainline | ntfs: detect mapping-pairs LCN accumulator overflow — classic fs/ntfs not in 6.12; removed in 6.9 |
|  | CVE-2026-53145 | `1a4f03d22fb6` | mainline | drm/gem: Try to fix change_handle ioctl, attempt 4 — no drm_gem_change_handle_ioctl() in 6.12 |
|  | CVE-2026-74342 | `6cccc49b027c` | mainline | kernfs: link kn to its parent before the LSM init hook — Bug commit 1e7cd8a53b72 (simple_xattr per-sb cache) is not in 6.12. |
|  | CVE-2026-74324 | `c7369a00860a` | mainline | wifi: mt76: mt7925: validate skb length in testmode query — mt7925 testmode (0a41b6751e4f) not in 6.12 |
|  | CVE-2026-72198 | `097cdfd0a55d` | mainline | ntfs: reject non-resident records for resident-only attributes — classic fs/ntfs not in 6.12; removed in 6.9 |
|  | CVE-2026-98897 | `27a9bc968d4a` | mainline | ksmbd: don't hold ci->m_lock while waiting for a lease break ack — fixed in 6.12.111 by stable 5de0527f7824 |
| does not build | CVE-2026-72365 | `ba6a9f6533c7` | mainline | netfs: Fix writethrough to use collection offload — 6.12 always queues write collection; no such flag |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | mainline | mm/khugepaged: write all dirty file folios when collapsing — fix already in 6.12.y as 9108ee3d5f70 |
|  | CVE-2026-80685 | `7441d6348c70` | mainline | mm/util: don't read __page_2 for order-1 folios in snapshot_page() — snapshot_page() (d863a12108f2) not in 6.12 |
|  | CVE-2026-80721 | `aa9f7cb2bd3a` | mainline | Bluetooth: ISO: ensure no dangling hcon references in iso_conn — already folded into stable 42c8bd6ac81e (backport of f958c7805b18) |
|  | CVE-2026-89826 | `8321b093fa6c` | mainline | drm/panthor: harden firmware build-info bounds checks — panthor_fw_read_build_info() from 9d443deb0441 not in 6.12 |
|  | CVE-2026-74639 | `2615f0fb90df` | mainline | ALSA: us144mkii: re-anchor capture URBs on resubmission — us144mkii driver not in 6.12 |
|  | CVE-2026-89862 | `0fb52cc63246` | mainline | scsi: qla2xxx: Fix BSG job leak on validate flash image error path — qla28xx_validate_flash_image() (d74181ca110e) not in 6.12 |
|  | CVE-2026-89675 | `62c0f6eaf050` | mainline | nfsd: fix UAF in async copy cancel and shutdown — nfsd4_copy() forces sync copies (stable 8d915bbf3926) |
|  | CVE-2026-98162 | `39f203209671` | mainline | smb/server: fix tree connection leak in smb2_tree_connect() — fixed in 6.12.114 by stable bd58a52738f7 |
|  | CVE-2026-89611 | `a83e82b0ec3a` | mainline | ntfs: validate non-resident attribute offsets — classic fs/ntfs not in 6.12; only ntfs3 |
|  | CVE-2026-89610 | `fea9e4488f38` | mainline | ntfs: verify run length exceeding volume boundary — classic fs/ntfs not in 6.12; removed in 6.9 |
|  | CVE-2026-89639 | `364b18323058` | mainline | cifs: use cifs_invalidate_cache() in cifs_do_truncate() for O_TRUNC — cifs_do_truncate() (110fee6b9bb5) not in 6.12; O_TRUNC goes through cifs_setattr() |
|  | CVE-2026-89632 | `05f78e6cf34e` | mainline | smb: client: fix use-before-check of ReparseDataLength in reparse_buf_ptr() — reparse_buf_ptr() // stops before reading ReparseDataLength |
|  | CVE-2026-98119 | `8fb45a934661` | mainline | netfs: break unbuffered write when netfs_alloc_subrequest() fails — write-side netfs_alloc_subrequest() uses mempool; never NULL |
|  | CVE-2026-98118 | `fed0b33e6c58` | mainline | netfs: Fix readahead synchronisation issues by loading all folios upfront — single-thread read collector from e2d46f2ec332 (6.14) not in 6.12 |
|  | CVE-2026-98296 | `4b837ebd0ea2` | mainline | Bluetooth: btintel_pcie: validate TX skb length in send_sync — stable 3d6ba6be9bef already checks the length in the only caller |
|  | CVE-2026-98616 | `4bcc4a92c603` | mainline | eth: fbnic: reset num_napi when the napi vectors are freed — 6.12 fbnic uses a napi list; no fbnic_dbg_down() |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment — BRBE driver (drivers/perf/arm_brbe.c) not in 6.12 |
|  | CVE-2026-98939 | `e3ee38c1bc0b` | mainline | x86/mm: Drop unnecessary PMD page copy when freeing — d5d8b8662e6e absent; change_page_attr_set_clr() takes no init_mm lock |
|  | CVE-2026-98719 | `8abbc76120a7` | mainline | KVM: SEV: Nullify "have run CPUs" mask pointer when freeing it — have_run_cpus not in 6.12 |
|  | CVE-2026-98843 | `8db55c5cd831` | mainline | netfs: zero gaps in read-gaps folio to avoid writing back stale data — 6.12 read collector zeroes short-read tails (netfs_clear_unread()) |
|  | CVE-2026-98839 | `39495ef5d6f8` | mainline | vt: selection: Fix unsigned underflow and slab-out-of-bounds read in paste_selection() — 6.12 checks buf_len > pasted under the lock in the loop |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — active ns refs (3a18f809184b) not in 6.12; put_nsproxy() only drops refs the new nsproxy owns |
|  | CVE-2026-99093 | `2fb552b0bee7` | mainline | mm: don't schedule deferred kernel page table freeing while booting — no deferred kernel page-table freeing (pagetable_free_kernel()) in 6.12 |

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 6.1 (base 6.1.193, `1ca1436ccc68`)

Already in tree: 93 · Other architectures (not built): 20 · cve/ backports no longer needed: 23

### Included (819)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-98353 | `00baeade709f` | stable-queue | RDMA/erdma: Use IRQ-safe XArray helpers for QP and CQ tables |
|  | CVE-2026-99665 | `fe2817e3d5ea` | stable-queue | mm/khugepaged: preserve dirty bits when collapsing PTE-mapped THPs |
|  | CVE-2026-99701 | `990d6c2194a9` | stable-queue | mm/ksm: fix userfaultfd protection during merge and unmerge |
|  | CVE-2026-143399 | `49f771d14578` | stable-queue | udf: validate vat20->lengthHeader and VAT inode size in udf_load_vat() |
|  | CVE-2026-143398 | `2ae35f090d02` | stable-queue | Input: destroy force-feedback device on input unregistration |
|  | CVE-2026-143394 | `e35a12dffd5d` | stable-queue | xfrm: zero-initialise km_event in the replay-notify path |
|  | CVE-2026-143382 | `5838f10563d5` | stable-queue | seg6: fix transport header for inner IPv4 with IP options |
|  | CVE-2026-143379 | `bda65e5115fe` | stable-queue | btrfs: scrub: fix lost wakeup and hang when cancelling a scrub that is finishing |
|  | CVE-2026-143378 | `8c66a6aa59a5` | stable-queue | btrfs: zoned: fix double free of bitmaps on clone failure |
|  | CVE-2026-143375 | `0e4a135aebc7` | stable-queue | ptp: drain virtual clock sysfs operations before unregistering children |
|  | CVE-2026-143374 | `3dea778260e3` | stable-queue | ptp: unwind partially completed virtual clock creation |
|  | CVE-2026-143373 | `5d5913710c81` | stable-queue | scsi: target: Validate REGISTER AND MOVE TransportID length |
|  | CVE-2026-143372 | `0a0257228be9` | stable-queue | tipc: reject attaching bearer of different media to the same occupied device |
|  | CVE-2026-143366 | `2066970324a1` | stable-queue | spi: pic32-sqi: fail transfer when the BD ring is exhausted |
|  | CVE-2026-143360 | `6d8118937ba4` | stable-queue | bpf: Don't let bpf_skb_adjust_room() raise gso_size to GSO_BY_FRAGS |
|  | CVE-2026-143359 | `58e39f8d58b1` | stable-queue | bpf: Reject non-IPv6 packets in BPF_LWT_ENCAP_SEG6 |
|  | CVE-2026-143357 | `45bcc58d5767` | stable-queue | bpf: Don't look for the SRH again in the End.BPF helpers |
|  | CVE-2026-143352 | `a9d08fe60fa7` | stable-queue | bpf: Move the transport header with the moved headers |
|  | CVE-2026-143351 | `ee36c9aa44ef` | stable-queue | bpf: Check the offset in bpf_skb_generic_{push,pop}() |
|  | CVE-2026-143350 | `5e96760b25fd` | stable-queue | bpf: lwt: Free the skb when bpf_xmit() fails to expand the headroom |
|  | CVE-2026-143347 | `031c403d13e5` | stable-queue | tcp: do not let tcp_collapse() drive sk_forward_alloc negative |
|  | CVE-2026-143343 | `41d78e9ac098` | stable-queue | net: stmmac: copy XDP metadata in AF_XDP zero-copy RX |
|  | CVE-2026-143332 | `1f8824fe7f6e` | stable-queue | vdpa: fix double free of the reply skb in vdpa_nl_cmd_dev_config_get_doit() |
|  | CVE-2026-143331 | `b179f21d2d8a` | stable-queue | vhost: reject invalid IOTLB update permissions |
|  | CVE-2026-143328 | `f4f6e9a9cb34` | stable-queue | virtio_blk: Reset device on probe error paths after DRIVER_OK |
|  | CVE-2026-143326 | `873363ac591a` | stable-queue | net: sparx5/lan969x: release the in-flight slot of a stale TX skb |
|  | CVE-2026-143322 | `82fa7bfab6b9` | stable-queue | ASoC: meson: axg-fifo: request the irq with the clock enabled |
|  | CVE-2026-143319 | `f0cf5a24cefe` | stable-queue | Bluetooth: hci_core: Initialize IRK before publication |
|  | CVE-2026-143317 | `f5cd268af1c6` | stable-queue | Bluetooth: hci_event: Clear explicit connect state on LE connection |
|  | CVE-2026-143314 | `f05bd61a3213` | stable-queue | Bluetooth: hci_sync: Protect resolving-list lookups |
|  | CVE-2026-143313 | `281ddc4e01ab` | stable-queue | Bluetooth: hci_core: Keep link-key filtering inside RCU |
|  | CVE-2026-143310 | `9ff737119177` | stable-queue | Bluetooth: hci_sync: Copy the resolving-list IRK under RCU |
|  | CVE-2026-143309 | `a7c5c18b7cc3` | stable-queue | Bluetooth: hci_core: Initialize advertising RPA work only once |
|  | CVE-2026-143300 | `3d8c5b714c18` | stable-queue | vhost-scsi: validate event queue descriptor direction |
|  | CVE-2026-143292 | `647b81ddefc6` | stable-queue | tcp: wait for TIME_WAIT teardown before freeing per-netns ehash |
|  | CVE-2026-143290 | `34cc22a9ce6a` | stable-queue | net: ethernet: mediatek: preserve sibling PPE bindings |
|  | CVE-2026-143285 | `000a9f4492ab` | stable-queue | nvmet-rdma: disconnect only established queues |
|  | CVE-2026-143284 | `a029f1b2fb13` | stable-queue | nvmet-tcp: limit the connections accepted per work run |
|  | CVE-2026-143283 | `86ae3841aea4` | stable-queue | nvmet-rdma: take a device off the list last |
|  | CVE-2026-143282 | `80095787f776` | stable-queue | nvmet-rdma: queue the release work under the mutex |
|  | CVE-2026-143277 | `4019af3afd72` | stable-queue | ipv4: Call rt_add_uncached_list() if !do_cache in ip_route_input_slow(). |
|  | CVE-2026-143275 | `39d31f76ad1b` | stable-queue | firmware: cs_dsp: Fix memory leak on cs_dsp_power_up() error path |
|  | CVE-2026-143274 | `15a80cc8263a` | stable-queue | Bluetooth: L2CAP: Clear request identifiers on incoming LE connections |
|  | CVE-2026-143273 | `547b1ae5ec50` | stable-queue | net: 8139cp: keep Rx masked while NAPI is scheduled |
|  | CVE-2026-143272 | `c6b41de4dd9f` | stable-queue | ip6mr: Serialize multicast router socket ownership |
|  | CVE-2026-143270 | `37dfd0efbfff` | stable-queue | net: bridge: disable MRP ports before the FDB flush in del_nbp() |
|  | CVE-2026-143267 | `683ff28ab18a` | stable-queue | netfilter: bridge: use DEBUG_NET_WARN_ON_ONCE in nf_ct_bridge_refrag() |
|  | CVE-2026-143266 | `364b200285bb` | stable-queue | netfilter: x_tables: check target name before accessing verdict |
|  | CVE-2026-143265 | `7af52bda65c0` | stable-queue | netfilter: nf_conntrack_sip: fix OOB read in ct_sip_parse_transport() |
|  | CVE-2026-143264 | `e95b3be75ae0` | stable-queue | netfilter: nf_tables: fix memleak when rule deletion fails with hardware offload |
|  | CVE-2026-143263 | `d1bb235aa409` | stable-queue | netfilter: nat: zero newrange before filling it in |
|  | CVE-2026-143262 | `fafbc4051123` | stable-queue | tcp: ipv6: free ireq->ipv6_opt after an RCU grace period |
|  | CVE-2026-143257 | `408b129aac48` | stable-queue | locking/osq: Fix unlink queue corruption |
|  | CVE-2026-143256 | `29066b0fc046` | stable-queue | net/mlx5e: IPoIB, Fix QPN lookup race |
|  | CVE-2026-143254 | `b4a2cc6d748d` | stable-queue | calipso: do not charge request socket options to the listener |
|  | CVE-2026-143252 | `2fc0b3070d6d` | stable-queue | tracing/probes: bound symstr stores to reserved length |
|  | CVE-2026-143238 | `b9d518902ff1` | stable-queue | NFS: Fix inverted cross-directory rename check |
|  | CVE-2026-143222 | `0edbc945eb9e` | stable-queue | af_unix: Remove gc_in_progress check in unix_peek_fpl(). |
|  | CVE-2026-143219 | `4b77d2792c3e` | stable-queue | net: protect negative destination advice with RCU |
|  | CVE-2026-143218 | `c78b47704934` | stable-queue | net: require a full socket in sock_confirm_neigh() |
|  | CVE-2026-143217 | `a45dbf182137` | stable-queue | ipvlan: make outbound skb headers writable |
|  | CVE-2026-143211 | `6a01fb125ba6` | stable-queue | ptp: kvm: x86: Leak clock_pair page if changing its encryption fails |
|  | CVE-2026-143205 | `c59f004734a2` | stable-queue | fou: gue: check IP version of held packets for direct IP encapsulation |
|  | CVE-2026-143202 | `5636e6732056` | stable-queue | udp: do not use a cross-family sk_rx_dst in early demux |
|  | CVE-2026-143198 | `3e8e22a1007a` | stable-queue | net: ena: Keep the RX buffer mapped if skb allocation fails |
|  | CVE-2026-143197 | `968f2b94a596` | stable-queue | tun: disallow setting IEEE 802.15.4 and 6LoWPAN link types via TUNSETLINK |
|  | CVE-2026-143195 | `19ec8416a76c` | stable-queue | igmp: use the joined device when leaving a multicast group |
|  | CVE-2026-143191 | `a9782a6f2bbd` | stable-queue | tcp: Pass req->rsk_listener to inet_csk_reqsk_queue_drop() in tcp_check_req(). |
|  | CVE-2026-143190 | `b507828c7b61` | stable-queue | net: usb: cdc_ncm: don't underflow the NDP room check |
|  | CVE-2026-143185 | `2b66f2cc7532` | stable-queue | Xen/gnttab: improve error handling in gnttab_dma_{alloc,free}_pages() |
|  | CVE-2026-99545 | `4059f8986c8f` | stable-queue | driver core: take parent lock on deferred probe |
|  | CVE-2026-142804 | `187a62f99da2` | stable-queue | driver core: take parent lock in async device attach |
|  | CVE-2026-99542 | `de0cffef897c` | stable-queue | ksmbd: deny access for an empty DACL instead of granting the request |
|  | CVE-2026-99506 | `824cc56bf43c` | stable-queue | mm/hugetlb: fix use-after-free of a new anon folio |
|  | CVE-2026-99467 | `0f29f84317c1` | stable-queue | media: marvell: mcam: stop DMA and cancel s_bh_work before freeing DMA buffers |
|  | CVE-2026-142794 | `ba2f1f92ddfa` | stable-queue | mm: khugepaged: fix folio is used after pte_unmap_unlock() |
|  | CVE-2026-99383 | `78f739858464` | stable-queue | smb: client: reclaim credits for decrypted reads with no matching mid |
|  | CVE-2026-99382 | `29bd6773187c` | stable-queue | smb: client: reject FIND data areas that run past the received response |
|  | CVE-2026-99275 | `4d8930afa344` | stable-queue | smb: client: reject short SESSION_SETUP responses |
|  | CVE-2026-99349 | `af208f36ae22` | stable-queue | rxrpc: Fix lack of short-send handling in rxrpc_kernel_send_data() |
|  | CVE-2026-139051 | `669bb5af15d4` | stable-queue | fs: make sure to call fsnotify_inoderemove() only once when inode is dead |
|  | CVE-2026-139038 | `00d87c379915` | stable-queue | media: microchip-isc: disable histogram and flush AWB work on teardown |
|  | CVE-2026-143419 | `5d69ed4cd4f9` | stable-queue | crypto: omap-des - fix crypto engine cleanup |
|  | CVE-2026-99939 | `cc0ce3fe8fac` | stable-queue | scsi: ufs: bsg: Complete the job on error |
|  | CVE-2026-99928 | `d42032c0fe3c` | stable-queue | mm/hugetlb: don't clear the resv_map of a VMA whose lock is held |
|  | CVE-2026-99881 | `493a77a9f20f` | stable-queue | ALSA: ua101: Bound packet copies by the PCM buffer size |
|  | CVE-2026-99831 | `ce94927fa417` | stable-queue | apparmor: fix profile leak when a policy load fails |
|  | CVE-2026-99679 | `bcf0b7f18ad1` | stable-queue | xfs: refuse a pNFS LAYOUTCOMMIT of a range without blocks |
|  | CVE-2026-99634 | `6d2cf411aba2` | stable-queue | mptcp: do not use Fast Open on MP_JOIN subflows |
|  | CVE-2026-99601 | `e614c3e35a66` | stable-queue | udf: check the unallocated space table when it is loaded |
|  | CVE-2026-99573 | `a1b4bd2c2c26` | stable-queue | KVM: arm64: vgic: Stop the target vcpu when disabling LPIs |
|  | CVE-2026-139797 | `aa2e38aabaae` | stable-queue | ocfs2/cluster: hold a reference on the heartbeat thread |
|  | CVE-2026-139793 | `b71c101bbb98` | stable-queue | inet: frags: bound the wmem charge of the socket completing a reassembly |
|  | CVE-2026-139765 | `3547f46c3199` | stable-queue | RDMA/hns: Fix missing CQE when UD QP use different SL |
|  | CVE-2026-139762 | `1a7bcf5324c8` | stable-queue | wifi: ath11k: fix NULL dereference in ahb remove when QMI init incomplete |
|  | CVE-2026-139749 | `10338c9085b4` | stable-queue | ACPI: APEI: GHES: Validate memory error section length before payload access |
|  | CVE-2026-139747 | `749eed0c7178` | stable-queue | remoteproc: imx_rproc: Allow mappings ending at region boundary |
|  | CVE-2026-139715 | `49fc5bc04eec` | stable-queue | firmware: arm_scmi: Protect xfer->async_done with xfer->lock |
|  | CVE-2026-139709 | `40a2b90f5190` | stable-queue | sit: charge ip_tunnel_prl_entry allocations to memcg |
|  | CVE-2026-139708 | `5c87bcb2f98d` | stable-queue | crypto: inside-secure - Zeroize temporary arrays on stack with sensitive data |
|  | CVE-2026-139705 | `ac1d6a65a1e1` | stable-queue | crypto: mxs-dcp - handle zero-length skcipher requests |
|  | CVE-2026-139687 | `3696326ca14c` | stable-queue | cxl/hdm: Reject switch decoder interleave ways that overflow targets |
|  | CVE-2026-139679 | `370ca0760b18` | stable-queue | md/raid5: reject a per-device size smaller than one chunk |
|  | CVE-2026-139668 | `178829f1b5b2` | stable-queue | crypto: qat - fix active_devs leak on crypto alg registration failure |
|  | CVE-2026-139657 | `da01399b90a7` | stable-queue | mm/gup: honour FOLL_PIN in NOMMU __get_user_pages_locked() |
|  | CVE-2026-139653 | `4c58fb8944a2` | stable-queue | wifi: rtl8xxxu: unwind incomplete receive startup |
|  | CVE-2026-139647 | `cb3a1364fed9` | stable-queue | crypto: qat - hold cfg->lock when accessing config sections |
|  | CVE-2026-139637 | `c5b33c86d86d` | stable-queue | serial: sh-sci: Unregister UART on sysfs setup failure |
|  | CVE-2026-139635 | `c43c348a8446` | stable-queue | bpf: Keep target extended until its last freplace link detaches |
|  | CVE-2026-139620 | `5a84b4424db8` | stable-queue | bpf: Fix uninit read for non-fetch atomics on partially spilled slots |
|  | CVE-2026-139618 | `b3861495d2b2` | stable-queue | bpf: Fix uninit read for helper mem args on partially spilled slots |
|  | CVE-2026-142922 | `238dfe02fb0a` | stable-queue | sysctl: unregister tables before freeing bitmap |
|  | CVE-2026-139593 | `05a078c97eb0` | stable-queue | RDMA/mlx5: Set QP event handler before firmware QPC insertion |
|  | CVE-2026-139576 | `33db1d9683b8` | stable-queue | RDMA/mlx4: Do not allow the user to write to the clock page |
|  | CVE-2026-99809 | `420bed9131db` | stable-queue | vfio/platform: prevent read-only region mappings from becoming writable |
|  | CVE-2026-99810 | `25fd8b27ee8d` | stable-queue | vfio/fsl-mc: prevent read-only region mappings from becoming writable |
|  | CVE-2026-142920 | `d41ee317c990` | stable-queue | rtc: ftrtc010: use devm clock APIs to fix use-after-disable in remove |
|  | CVE-2026-139546 | `84366fb547ed` | stable-queue | iommu/arm-smmu-v3: Ensure L2 tables are visible before L1 ptrs |
|  | CVE-2026-139543 | `92feb036a2d3` | stable-queue | scsi: scsi_debug: Avoid 32-bit overflow in WRITE SCATTERED offsets |
|  | CVE-2026-139538 | `2888520bdcbe` | stable-queue | iommu/arm-smmu-v3: Don't rb_erase() a never-inserted stream node |
|  | CVE-2026-139527 | `77e3ffcf6906` | stable-queue | drm/msm/a5xx: don't read the GPMU registers on GPUs without a GPMU |
|  | CVE-2026-139519 | `7f662eb1807e` | stable-queue | dlm: validate node weights before building member array |
|  | CVE-2026-143443 | `57938e0c2a24` | stable-queue | dmaengine: ste_dma40: Fix logical channel bounds check |
|  | CVE-2026-143442 | `e66a9dbe04c7` | stable-queue | dmaengine: ste_dma40: Fix event group bounds |
|  | CVE-2026-139513 | `852c08d6a991` | stable-queue | ipv4: reserve one IP ID per segment for UDP GSO packets |
|  | CVE-2026-142940 | `b8286bc7fe52` | stable-queue | wifi: mt76: mt7915: unregister thermal cooling device on hwmon failure |
|  | CVE-2026-139493 | `158c1145fe7d` | stable-queue | wifi: mt76: fix wcid->pktid corruption in mt76_wcid_cleanup() |
|  | CVE-2026-139482 | `131f7d7abf0f` | stable-queue | fs/ntfs3: check return values in indx_delete_entry() |
|  | CVE-2026-139481 | `237782c3d416` | stable-queue | net: stmmac: fix TX coalesce race and div-by-zero in XDP/legacy path |
|  | CVE-2026-142917 | `5676e013f16a` | stable-queue | ALSA: hda: Use linked list for jack table |
|  | CVE-2026-139476 | `7e1ad3c55baa` | stable-queue | ALSA: hda: Don't free card at probe error in vga_switcheroo handler |
|  | CVE-2026-139464 | `22d8e38161c7` | stable-queue | wifi: mac80211: limit injected HT/VHT MCSes |
|  | CVE-2026-139463 | `baf0d4feed2f` | stable-queue | wifi: mac80211: fix mbssid/rnr allocation in beacon data |
|  | CVE-2026-139449 | `3255d6b83491` | stable-queue | RDMA/rtrs-clt: Fix recv repost to satisfy ib_drain_rq |
|  | CVE-2026-139448 | `d37e98844afe` | stable-queue | RDMA/core: Clear driver_udata before destroying objects in rdma_core |
|  | CVE-2026-139442 | `682d6bb5f783` | stable-queue | ALSA: control_led: Fix deadlock between sysfs writes and card disconnect |
|  | CVE-2026-139433 | `f5166f53b60b` | stable-queue | btrfs: roll back sprout setup after device add failure |
|  | CVE-2026-139420 | `fbaccb1b19c7` | stable-queue | ALSA: hda: intel: Don't free card in the probe work |
|  | CVE-2026-139417 | `c9ba86f54117` | stable-queue | platform/x86/amd/pmc: clear devm-managed pointers on remove to prevent stale reuse |
|  | CVE-2026-139416 | `8c3529f0a8fa` | stable-queue | ALSA: rawmidi: Drain input work before freeing the runtime |
|  | CVE-2026-139414 | `466612f8a802` | stable-queue | RDMA/efa: Fix race between admin command timeout and completion |
|  | CVE-2026-99818 | `80218408836f` | stable-queue | fs/ntfs3: do not mark frame pages uptodate on read error |
|  | CVE-2026-142904 | `1b1c0e87cfe7` | stable-queue | veth: clear rx queue hint in veth_xmit |
|  | CVE-2026-139364 | `16f25d326e5d` | stable-queue | irqchip/mst-intc: Validate the DT interrupt range |
|  | CVE-2026-139360 | `c126e07bde21` | stable-queue | spi: omap2-mcspi: handle DMA setup failures |
|  | CVE-2026-139353 | `f0ecc305442f` | stable-queue | ASoC: rt5645: Shut down the button timer on removal |
|  | CVE-2026-139342 | `31b564f70d88` | stable-queue | net: use the full socket in sk_mc_loop() |
|  | CVE-2026-139334 | `bca2cf55a733` | stable-queue | btrfs: drop the extent maps of the written part of a failed ordered extent |
|  | CVE-2026-139333 | `4e89aff9ad6f` | stable-queue | btrfs: update the inode item when removing a free space inode |
|  | CVE-2026-139332 | `2d1f101ee619` | stable-queue | bpf: Claim the per-CPU send_signal irq_work before filling it |
|  | CVE-2026-139326 | `b3ca872947ef` | stable-queue | bpf: Use the frame mem type in devmap egress XDP |
|  | CVE-2026-139322 | `dfcd17659112` | stable-queue | bpf: Reject sleepable programs for task_vma iterator |
|  | CVE-2026-139320 | `ee4f44e0e3c8` | stable-queue | bpf: Look at all 64 bits of a BPF_JSET mask on 32-bit |
|  | CVE-2026-139318 | `3ccd700543f1` | stable-queue | bpf: Read the probe of a perf event under event_mutex |
|  | CVE-2026-139303 | `7fa323d77688` | stable-queue | bpf: Assume no bounds for buffers behind a tail call |
|  | CVE-2026-139301 | `cd0490e671d7` | stable-queue | bpf: Assume no bounds for a writable tp with tail calls |
|  | CVE-2026-139300 | `7fe348f18b37` | stable-queue | bpf: Don't take an extension for a writable raw tracepoint program |
|  | CVE-2026-139297 | `fcbfa99aa657` | stable-queue | bpf: Don't let an extension reach further into the context than its target |
|  | CVE-2026-139295 | `4eaf4d71b91a` | stable-queue | bpf: Keep the symbols of a program until it has ended |
|  | CVE-2026-139293 | `f99351272933` | stable-queue | bpf, cpumap: Hold the device of frames in the queue |
|  | CVE-2026-139286 | `1c1dda9ba9f3` | stable-queue | bpf: Zero-extend the index in inlined bpf_get_func_arg() |
|  | CVE-2026-139273 | `a7d4d780f34b` | stable-queue | ALSA: aloop: Keep shared timer callbacks alive through close |
|  | CVE-2026-139267 | `bb75e5580b15` | stable-queue | RDMA/mlx5: Validate priority in STEERING_ANCHOR_CREATE handler |
|  | CVE-2026-139255 | `fece8420e76f` | stable-queue | xsk: freeze deferred pool teardown without blocking unregister |
|  | CVE-2026-139233 | `d34d38ab0c62` | stable-queue | ksmbd: fix iface_list use-after-free during server reset |
|  | CVE-2026-142938 | `b0e4ea3a0cd4` | stable-queue | virtio-net: fix frag overflow in big packets receive |
|  | CVE-2026-142895 | `baed735a956f` | stable-queue | maple_tree: fix maple_range_64 crashes in RCU mode |
|  | CVE-2026-139198 | `3f7655f0d918` | stable-queue | ceph: wait for pending fscache write in write_folio_nounlock() |
|  | CVE-2026-139186 | `a204e9c001df` | stable-queue | gtp: hold RCU in gtp_genl_send_echo_req() |
|  | CVE-2026-142894 | `fbea154a8664` | stable-queue | net/rds: do not fail init when CONFIG_SYSCTL=n |
|  | CVE-2026-139166 | `ef8f0a1d888e` | stable-queue | devlink: region: fix snapshot id leak on kernel-allocated ids |
|  | CVE-2026-139161 | `1c8a70075235` | stable-queue | tls: keep TX and RX hardware offload on the same device |
|  | CVE-2026-139145 | `4def096314cf` | stable-queue | blk-cgroup: don't free a blkg with its punt work queued |
|  | CVE-2026-139144 | `020f61242d6e` | stable-queue | blk-iolatency: flush enable_work after going offline |
|  | CVE-2026-139129 | `0f4a9e682f7f` | stable-queue | xattr: always invoke cap_convert_nscap() for security.capability writes |
|  | CVE-2026-139121 | `89a2381482d8` | stable-queue | blk-mq: exit the hctxs of a queue under tag_list_lock |
|  | CVE-2026-139117 | `a439d3fe3ec2` | stable-queue | drbd: stop the start_resync timer of a dying device |
|  | CVE-2026-139111 | `0150554a3f38` | stable-queue | blk-iocost: publish hweights as one atomic value |
|  | CVE-2026-139108 | `449195a4bb7d` | stable-queue | apparmor: fix table_size() integer overflow on 32 bit |
|  | CVE-2026-139107 | `e667fc72f7f4` | stable-queue | apparmor: convert duplicated dfa transitions to match_char() |
|  | CVE-2026-139106 | `2f764c08bb19` | stable-queue | apparmor: check connect permission for SCTP |
|  | CVE-2026-139103 | `1b2f02fb4ba9` | stable-queue | eth: bnxt: don't leak buffers when XDP agg buffer allocation fails |
|  | CVE-2026-139098 | `dbd62ad55a4c` | stable-queue | tcp: avoid double destroy in tcp_abort() of an unaccepted child |
|  | CVE-2026-139097 | `7a82f9a06459` | stable-queue | apparmor: fix check SCTP bind, and connect permission checks |
|  | CVE-2026-139597 | `89abac4b60b7` | stable-queue | RDMA/vmw_pvrdma: Pin QP and SRQ rings writable to match device DMA write access |
|  | CVE-2026-143183 | `094c53d29949` | stable-queue | KEYS: Reject descriptions larger than KEY_MAX_DESC_SIZE |
|  | CVE-2026-143182 | `7a7f70ff7b26` | stable-queue | KEYS: Verify the key identity in __key_unlink_begin |
|  | CVE-2026-143181 | `5d3253451850` | stable-queue | ALSA: caiaq: Kill EP1 URB before unregistering the input device |
|  | CVE-2026-143180 | `eed0e9583a29` | stable-queue | ALSA: usb-audio: Drop capture packets with bogus actual_length |
|  | CVE-2026-143178 | `318fdb75f4dc` | stable-queue | mmc: meson-gx: report busy from DAT0 alone |
|  | CVE-2026-143174 | `9f4413e522fa` | stable-queue | eventpoll: wake the next waiter when a woken waiter is killed |
|  | CVE-2026-143173 | `ac4b449b39e6` | stable-queue | aio: don't let exit_aio() return before complete() is done |
|  | CVE-2026-143172 | `9c52ebe9c89d` | stable-queue | mm/mmzone: read the zoneref slot once in zonelist_zone() |
|  | CVE-2026-143169 | `7bfcf81b1cb4` | stable-queue | mm/page_alloc: keep the pagesets of an empty zone |
|  | CVE-2026-143165 | `74a7db839308` | stable-queue | net: dst_metadata: fix memcmp overread in skb_metadata_dst_cmp |
|  | CVE-2026-31448 | `5422fe71d26d` | stable-queue | ext4: avoid infinite loops caused by residual data |
|  | CVE-2026-143164 | `1d5e2c57e9ff` | stable-queue | macsec: reject frames that decapsulate into runt Ethernet frames |
|  | CVE-2026-143161 | `8d5ce4751fad` | stable-queue | net/rds: Do not unpin a page after a failed atomic pin |
|  | CVE-2026-143158 | `e573df093ef8` | stable-queue | net: bridge: use one headroom snapshot for ND replies |
|  | CVE-2026-143154 | `c47e766c5307` | stable-queue | tls: only install push_pending_record for a TX context |
|  | CVE-2026-143149 | `549484dd3e80` | stable-queue | seg6: validate state in netfilter continuations |
|  | CVE-2026-143148 | `d75e5cd72995` | stable-queue | mptcp: reject DATA_ACKs against a reversed send interval |
|  | CVE-2026-143147 | `0f47fce51a98` | stable-queue | ipv4: keep XFRM headers out of corked skb lengths |
|  | CVE-2026-143146 | `fd3d73286662` | stable-queue | ipv4: fib_trie: prevent speculative out-of-bounds child access |
|  | CVE-2026-143145 | `f778e80b3daf` | stable-queue | ipv6: fix cached route reuse for control messages |
|  | CVE-2026-143144 | `08a1eb7a634f` | stable-queue | ipv6: reject routes without an inet6_dev |
|  | CVE-2026-143143 | `1e0808008e44` | stable-queue | ipvs: Defer application parent freeing until after RCU readers |
|  | CVE-2026-143142 | `832aa3e89e80` | stable-queue | ipvs: fix protocol data lifetime during namespace teardown |
|  | CVE-2026-143140 | `19a227903e65` | stable-queue | hv_netvsc: Stop PPI parsing on invalid metadata |
|  | CVE-2026-143134 | `17c2e41736b6` | stable-queue | netfilter: xt_recent: do not call remove_proc_entry() under recent_lock |
|  | CVE-2026-143131 | `1ae84bdd736f` | stable-queue | net/sched: sch_teql: reject qdiscs from another network namespace |
|  | CVE-2026-143130 | `7d02c07c738b` | stable-queue | net/sched: act_ife: encode configured zero metadata values |
|  | CVE-2026-143129 | `11dbce090834` | stable-queue | net/sched: act_ife: require a full Ethernet header on egress |
|  | CVE-2026-143127 | `151d95a1e696` | stable-queue | NFSv4: Prevent indefinite waits for out-of-order OPEN stateids |
|  | CVE-2026-143123 | `dbce972650ed` | stable-queue | openvswitch: advance by the real header length in get_ipv6_ext_hdrs() |
|  | CVE-2026-143119 | `eeca795cec6d` | stable-queue | Bluetooth: hci_qca: fix use-after-free in ibs debugfs files |
|  | CVE-2026-143118 | `1f2ac56137c5` | stable-queue | Bluetooth: L2CAP: Keep recvmsg from resuming a closed channel |
|  | CVE-2026-143112 | `e9ce64dce975` | stable-queue | crypto: essiv - fix use-after-free in AEAD path |
|  | CVE-2026-143108 | `ebf5025b0d98` | stable-queue | fs/adfs: bound directory entry name length in adfs_fplus_getnext() |
|  | CVE-2026-143107 | `fbdc020ee1b8` | stable-queue | fs/proc: fix the write length returned by proc_sys_call_handler() |
|  | CVE-2026-143100 | `f8623ce59649` | stable-queue | software node: only let the owner release a managed node |
|  | CVE-2026-143098 | `0a385f668ba7` | stable-queue | tpm: eventlog: check the payload size before reading tag events |
|  | CVE-2026-143093 | `0dc2a4dac3d0` | stable-queue | x86/mm: Ensure write visibility during LDT installation |
|  | CVE-2026-143092 | `7620a997e485` | stable-queue | xen/gntdev: fix deadlock between map ioctl and mmap |
|  | CVE-2026-143090 | `702ba3c80a87` | stable-queue | xen/pvcalls: unwind pvcalls_new_active_socket() step by step |
|  | CVE-2026-143089 | `6b3feb6bfa9a` | stable-queue | xen/pvcalls: destroy the per-socket workqueue on release |
|  | CVE-2026-143088 | `a2996d892d01` | stable-queue | hwmon: (scmi) Check channel config allocation |
|  | CVE-2026-143084 | `05852c8b70f2` | stable-queue | sctp: abort unordered partial delivery when its message is skipped |
|  | CVE-2026-143083 | `665b4149e91b` | stable-queue | sctp: avoid requeueing pending control chunks |
|  | CVE-2026-143082 | `5b9cfc6491a6` | stable-queue | sctp: fix I-FORWARD-TSN handling of fragments on other streams |
|  | CVE-2026-143081 | `173712d868eb` | stable-queue | sctp: reset stored flag for each association |
|  | CVE-2026-143074 | `dda63dd136ba` | stable-queue | wifi: ath9k_htc: do not start ANI before the first channel is set |
|  | CVE-2026-143071 | `f3c45d5b741a` | stable-queue | wifi: cfg80211: release rejected nontransmitted BSS reference |
|  | CVE-2026-143067 | `339564c7ac50` | stable-queue | wifi: mac80211: recheck injected headers after removing FCS |
|  | CVE-2026-143066 | `f7670bcdf650` | stable-queue | wifi: mac80211: recheck the IBSS station limit before insertion |
|  | CVE-2026-143065 | `27e29a077b48` | stable-queue | wifi: mac80211: recheck the OCB station limit before insertion |
|  | CVE-2026-143062 | `3029ca2112d7` | stable-queue | wifi: mac80211: bound pending IBSS station allocations |
|  | CVE-2026-143061 | `ee1a5e92dba0` | stable-queue | wifi: mac80211: bound pending OCB station allocations |
|  | CVE-2026-143058 | `baa14758afb3` | stable-queue | gpio: brcmstb: fix UAF after IRQ domain setup failure |
|  | CVE-2026-143056 | `ab9102375b7c` | stable-queue | gpio: sodaville: fix use-after-free bug when registering the irqchip |
|  | CVE-2026-143047 | `0584b02669c3` | stable-queue | smb: client: bound invalid NTLMSSP signature diagnostic |
|  | CVE-2026-143041 | `fce78321f1b5` | stable-queue | smb: client: hold the inode across cifs_oplock_break() |
|  | CVE-2026-143031 | `0550d3b14e00` | stable-queue | dm log userspace: drop the device reference on error |
|  | CVE-2026-143027 | `8b97b168eb4d` | stable-queue | dm cache: reject kcopyd client destory if it setup failed |
|  | CVE-2026-143026 | `8f611fe94a78` | stable-queue | dm mpath: fix buffer overflow in parse_hw_handler() |
|  | CVE-2026-143024 | `406d576cc457` | stable-queue | dm-sysfs: fix misbehavior if kobject_init_and_add fails |
|  | CVE-2026-143023 | `fa887f2ebee7` | stable-queue | dm persistent data: don't ignore writeback errors |
|  | CVE-2026-143022 | `b27523a0781a` | stable-queue | dm persistent data: don't leak bufio buffer if find_leaf fails |
|  | CVE-2026-143019 | `73174b4bb6fc` | stable-queue | dm snapshot: fix discard writing into the next COW chunk |
|  | CVE-2026-143018 | `9bb1d14877f4` | stable-queue | dm zoned: back off when reclaim cannot make progress |
|  | CVE-2026-143017 | `dab527d83462` | stable-queue | dm zoned: do not reclaim a random zone into another random zone |
|  | CVE-2026-143016 | `d12afc2f9ed6` | stable-queue | dm-cache: fix NULL pointer dereference on open failure |
|  | CVE-2026-143014 | `6fed9e26810f` | stable-queue | dm-crypt: defer async write submission to write thread |
|  | CVE-2026-143013 | `875a7161fe15` | stable-queue | dm-integrity: don't recalculate with HMAC because of a dirty bitmap |
|  | CVE-2026-143012 | `11b5cd14c0ee` | stable-queue | dm-raid: bound array_position before indexing failed_devices |
|  | CVE-2026-143009 | `5d1d814408c1` | stable-queue | vt: serialise the producers of the flip buffer |
|  | CVE-2026-143007 | `5a0c88567a5e` | stable-queue | comedi: ni_660x: don't poll without a DMA channel |
|  | CVE-2026-143006 | `fd4c92bbd3a6` | stable-queue | iio: hid-sensors: fix a division by zero |
|  | CVE-2026-143003 | `a36b3db60466` | stable-queue | misc: bcm-vk: fix DMA allocation memory leak |
|  | CVE-2026-143000 | `08daebfd63e9` | stable-queue | serial: 8250_lpss: don't divide by 0 above 6.25 Mbaud |
|  | CVE-2026-142996 | `7ada442f5ef7` | stable-queue | serial: samsung: don't leak the tty on an RX IRQ |
|  | CVE-2026-142995 | `eedf2cf3505c` | stable-queue | serial: samsung: put the previous baud clock |
|  | CVE-2026-142993 | `ab89a9dab02d` | stable-queue | USB: serial: garmin_gps: fix deadlock on reset request |
|  | CVE-2026-142992 | `f184ae84a5d1` | stable-queue | USB: serial: oti6858: fix the teardown order in close |
|  | CVE-2026-142990 | `fdaca1386941` | stable-queue | usb: usbtest: prevent divide by zero in simple_io() with zero length |
|  | CVE-2026-142989 | `5b4b83c2ffe8` | stable-queue | usb: typec: ucsi: Set ucsi->connector before enabling notifications |
|  | CVE-2026-142987 | `450fa94d7ae9` | stable-queue | usb: gadget: f_mass_storage: take filesem in nofua store to fix backing-file UAF |
|  | CVE-2026-142986 | `78a8d6537f1d` | stable-queue | usb: gadget: f_midi: fix UAF race during IN request handling |
|  | CVE-2026-142985 | `ea6cf69ad03c` | stable-queue | usb: gadget: u_serial: fix NULL deref in gs_close() after failed open |
|  | CVE-2026-142983 | `61575534fb05` | stable-queue | usb: dwc3: gadget: Recover from End Transfer timeout |
|  | CVE-2026-142982 | `5eb11b1647b0` | stable-queue | usb: dwc3: gadget: Reject requests to a disabled endpoint |
|  | CVE-2026-142981 | `7c9bc134e5b3` | stable-queue | usb: dwc3: gadget: Reset endpoint flags on controller start |
|  | CVE-2026-142980 | `af91c6322e63` | stable-queue | usb: dwc3: gadget: Track a timed out End Transfer |
|  | CVE-2026-142979 | `a2e52ccce044` | stable-queue | w1: ds2805: use the bus mutex to talk on the bus |
|  | CVE-2026-142978 | `5bc51235d0ad` | stable-queue | w1: ds28e04: use the bus mutex to talk on the bus |
|  | CVE-2026-142977 | `847fa880a3e1` | stable-queue | w1: netlink: drop the slave after the bus is unlocked |
|  | CVE-2026-142976 | `dfc57752ec53` | stable-queue | w1: remove the master's files before taking its locks |
|  | CVE-2026-142975 | `8599e08648c0` | stable-queue | w1: use the bus mutex for the "rw" file |
|  | CVE-2026-142974 | `c0eadd2e06e5` | stable-queue | w1: w1_therm: leave the slaves of other families alone |
|  | CVE-2026-142971 | `ca783a2d55b3` | stable-queue | USB: serial: garmin_gps: validate packet data length in nat_receive() |
|  | CVE-2026-142970 | `a3d43b39032c` | stable-queue | USB: serial: sierra: validate URB length in instat callback |
|  | CVE-2026-142969 | `0e0b1fcfb80c` | stable-queue | USB: serial: upd78f0730: fix NULL-deref on hangup |
|  | CVE-2026-142968 | `ae22e9b6412e` | stable-queue | USB: serial: io_edgeport: fix NULL-deref on early status |
|  | CVE-2026-142967 | `839ff5fa3099` | stable-queue | USB: serial: io_edgeport: fix potential close() use-after-free |
|  | CVE-2026-142966 | `a0403880a0a6` | stable-queue | USB: serial: io_edgeport: fix potential NULL-deref at open |
|  | CVE-2026-142964 | `50613e6380db` | stable-queue | USB: serial: io_edgeport: fix potential use-after-free on disconnect |
|  | CVE-2026-142963 | `fd7334314f63` | stable-queue | iio: accel: kxsd9: Fix potential use-after-free on removal |
|  | CVE-2026-142962 | `d0c8bd5d18a4` | stable-queue | iio: gyro: bmg160: reject duplicate event disable |
|  | CVE-2026-142960 | `9a60b35fe458` | stable-queue | iio: imu: kmx61: reject duplicate event disable |
|  | CVE-2026-142959 | `bd63c89aac56` | stable-queue | iio: light: tsl2591: don't divide by zero |
|  | CVE-2026-142956 | `dff701806ab6` | stable-queue | iio: trigger: Return an error when the trigger has no free irq |
|  | CVE-2026-142955 | `bcb42672751a` | stable-queue | fou: reserve headroom before pushing the encap header |
|  | CVE-2026-142951 | `ce09d8c13a15` | stable-queue | sctp: fix skb_over_panic when adding addresses with a pending delete of another family |
|  | CVE-2026-142950 | `ba1213be15c6` | stable-queue | nvme: fix deadlock on nvme_subsystems_lock in nvme_init_subsystem() |
|  | CVE-2026-142949 | `aa40afa831eb` | stable-queue | tcp: fix NULL pointer dereference when restarting a Fast Open listener |
|  | CVE-2026-98570 | `87cd6b717e40` | stable-queue | net: ipv6: keep room for the mac header in dst_dev_overhead() |
|  | CVE-2026-97975 | `9b851b09b392` | stable-queue | Bluetooth: hci_sysfs: Fix NULL pointer dereference in device_del() |
|  | CVE-2026-98959 | `858bee1c7785` | stable-queue | btrfs: fix xattr replace when multiple xattrs are packed in the same item |
|  | CVE-2026-143170 | `7d9c29ed8fee` | stable-queue | mm/page_alloc: don't undo another isolation in alloc_contig_range |
|  | CVE-2026-143156 | `1fa415883c37` | stable-queue | xprtrdma: serialize unmap_sync with xprt_disconnect |
|  | CVE-2026-143152 | `1c46780dec48` | stable-queue | tcp: do not coalesce segments after FIN |
|  | CVE-2026-143137 | `c817ec1b0687` | stable-queue | net: gro: do not undo remote checksum offload on merged packets |
|  | CVE-2026-143128 | `c164a431a646` | stable-queue | net: wait for in-flight device unregistrations before netns dismantle |
|  | CVE-2026-143122 | `59f139814086` | stable-queue | perf/core: Do not resurrect cpuctx->cgrp after last cgroup event exit |
|  | CVE-2026-143113 | `828c3b265b6d` | stable-queue | crypto: caam - reject overlong RSA CRT parameters |
|  | CVE-2026-143086 | `f7141257dd67` | stable-queue | sched/core: Fix cpuset_mutex double unlock in __sched_setscheduler() |
|  | CVE-2026-143029 | `648320de920b` | stable-queue | dm: fix infinite loop in dm_blk_do_report_zones() |
|  | CVE-2026-90373 | `6486e11a6e2f` | stable-queue | wifi: mt76: mt7915: clear wcid mask under mutex after RCU pointer clear |
|  | CVE-2026-53178 | `88e994c57a79` | stable-queue | staging: rtl8723bs: rtw_mlme: add bounds checks before ie_length subtraction |
|  | CVE-2026-143120 | `868c886f45f7` | stable-queue | Bluetooth: btusb: fix use-after-free in force_poll_sync |
|  | CVE-2026-143204 | `8cc3aef0cb19` | stable-queue | tcp: Do not allow buggy transitions between ehash and lhash2. |
|  | CVE-2026-142958 | `b8ed91659065` | stable-queue | iio: proximity: sx9500: ignore event config writes that don't change state |
|  | CVE-2026-143179 | `c931c51681e3` | stable-queue | mmc: omap: synchronize clock timer before disabling fclk |
|  | CVE-2026-143155 | `2a24ba1694f1` | stable-queue | vsock/virtio: clear vqs[] to avoid a UAF on a failed PM restore |
|  | CVE-2026-143153 | `2b9fd1a0abf0` | stable-queue | tcp: free saved_syn after an RCU grace period |
|  | CVE-2026-143141 | `f17b293d155f` | stable-queue | gtp: free the skb after handling an echo response |
|  | CVE-2026-143135 | `82052e5b5ec3` | stable-queue | netfilter: nf_dup: preserve guard across NFQUEUE reinjection |
|  | CVE-2026-143106 | `2d956723e82c` | stable-queue | fs/splice: clamp an over-reported write_iter result |
|  | CVE-2026-143097 | `c22052a01269` | stable-queue | tpm: flush timeout work outside buffer_mutex to avoid deadlock |
|  | CVE-2026-143095 | `7b9e6f7bc13c` | stable-queue | spi: tegra210-quad: Track DMA mapping state |
|  | CVE-2026-143087 | `8127ec8458df` | stable-queue | sched/uclamp: Reject clamp values above SCHED_CAPACITY_SCALE |
|  | CVE-2026-143076 | `f1d9b7a3fe99` | stable-queue | tracing/probes: Check enabled and busy state before unlinking sibling probes |
|  | CVE-2026-143073 | `989f47c56e48` | stable-queue | wifi: mac80211_hwsim: ignore non-generic netlink releases |
|  | CVE-2026-143068 | `745f5d04395d` | stable-queue | wifi: mac80211: drain link readers before stopping removed links |
|  | CVE-2026-98834 | `26300879cd8e` | stable-queue | mtd: core: avoid double-free of OTP NVMEM device |
|  | CVE-2026-143036 | `8deaf64a59a2` | stable-queue | smb: client: skip NULL channel in __cifs_put_smb_ses() |
|  | CVE-2026-142984 | `1981b53c2b52` | stable-queue | usb: gadget: u_serial: pin ports while TTYs are installed |
|  | CVE-2026-143035 | `ffb59029c0d5` | stable-queue | smb: client: validate descriptor headers before query result allocation |
|  | CVE-2026-143028 | `c834161ded1a` | stable-queue | dm: fix use-after-free when dm_get_device() widens the open mode |
|  | CVE-2026-143050 | `720f40c05b27` | stable-queue | ovl: reject different lower idmaps on the same fs |
|  | CVE-2026-142957 | `36eeb26031e9` | stable-queue | iio: temperature: hid-sensor-temperature: Use per-instance callbacks |
|  | CVE-2026-143052 | `7031366be218` | stable-queue | ovl: do not read the flags of a put upper dentry in lookup |
|  | CVE-2026-143021 | `d7216d7be2bb` | stable-queue | dm snapshot: fix discard_granularity unit in snapshot_io_hints |
|  | CVE-2026-142961 | `bbe4f3f668ba` | stable-queue | iio: humidity: hid-sensor-humidity: Use per-instance callbacks |
|  | CVE-2026-46282 | `aac0a51b1670` | stable-queue | iio: frequency: admv1013: fix NULL pointer dereference on str |
|  | CVE-2026-68107 | `3b4082fabc67` | stable-queue | drm/amdgpu/vcn4: avoid rereading IB param length |
|  | CVE-2026-43500 | `aa54b1d27fe0` | stable-queue | rxrpc: Also unshare DATA/RESPONSE packets when paged frags are present |
|  | CVE-2026-98427 | `7f4a5ec6258f` | stable-queue | net/sched: codel: bound the dropping loop per dequeue call |
|  | CVE-2026-99643 | `eadce52a9ef6` | stable-queue | khugepaged: fix readahead lock inversion in collapse_file() |
|  | CVE-2026-98598 | `0346ec2f080b` | stable-queue | ipv6: Prevent rt6_insert_exception() for dying fib6_info. |
|  | CVE-2024-27023 | `855678ed8534` | mainline | md: Fix missing release of 'active_io' for flush |
|  | CVE-2024-41149 | `85672ca9ceea` | mainline | block: avoid to reuse `hctx` not removed from cpuhp callback list |
|  | CVE-2025-68781 | `41ca62e3e21e` | mainline | usb: phy: fsl-usb: Fix use-after-free in delayed work during device removal |
|  | CVE-2026-23451 | `b7405dcf7385` | mainline | bonding: prevent potential infinite loop in bond_header_parse() |
|  | CVE-2026-72434 | `4a597a87e2e2` | mainline | netfilter: ipset: make sure gc is properly stopped — 6.1 cancel_delayed_work_sync() holds PENDING; the self-requeue in gc fails, so gc cannot run after cancel. |
|  | CVE-2026-93184 | `3359ba93d01a` | mainline | ASoC: fsl_audmix: rework runtime PM handling in probe |
|  | CVE-2026-139071 | `3982d2eeb1bd` | mainline | media: streamzap: Add missing rc_unregister_device() |
|  | CVE-2026-68085 | `1b0d946d6f08` | mainline | Bluetooth: hci_uart: clear HCI_UART_SENDING when write_work is canceled |
|  | CVE-2026-68245 | `04cc4aa3617b` | mainline | drm/amdgpu: fix lifetime issue of amdgpu_vm_get_task_info_pasid() |
|  | CVE-2026-92491 | `2224b622260b` | mainline | firmware: arm_scmi: Roll back partial protocol table registration |
|  | CVE-2026-139047 | `a691c5498641` | mainline | media: cx231xx-audio: drain wq_trigger before audio fini |
|  | CVE-2026-80579 | `95e647d2a530` | mainline | fbdev: clear fb_info->mode before deleting a videomode |
|  | CVE-2026-99464 | `af452b9e0133` | mainline | media: redrat3: fix UAF in probe error path leaving rc device registered |
|  | CVE-2026-90199 | `20fd9f64c005` | mainline | fs/ntfs3: reject out-of-range evcn in mi_enum_attr() |
|  | CVE-2026-98161 | `c644a2f8fef5` | mainline | nvdimm: pmem: keep PREFLUSH before data writes |
|  | CVE-2026-98364 | `9fa903b24b1f` | mainline | xfrm: hold net_device reference under RCU in bundle creation |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-98058 | `d05524794240` | mainline | bpf: Mark syscall helpers as sleepable |
|  | CVE-2026-98321 | `cbdd39ce4253` | mainline | netfilter: nf_nat: unregister and release hooks on error |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98285 | `2842ce397dd0` | mainline | net: bridge: vlan: fix bugs caused by switchdev deletion errors |
|  | CVE-2026-98828 | `93ce8ea70451` | mainline | wifi: ath9k: reject short WMI command responses |
|  | CVE-2026-98740 | `b62a264163ca` | mainline | EDAC/altera: Drop __init from ECC setup paths for re-probe safety |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-98966 | `184b5ddf82d4` | mainline | bonding: fix the program leak when XDP is replaced |
|  | CVE-2026-138902 | `ca552e3140e7` | mainline | ASoC: codecs: rt5682s: disable jack detection work on shutdown |
|  | CVE-2026-99444 | `5c1c602463d5` | mainline | power: supply: sbs-battery: disable polling before supply teardown |
|  | CVE-2026-98980 | `8189ab688f5a` | mainline | namei: don't reveal overmounted entries in refwalk |
|  | CVE-2026-99953 | `49184daab016` | mainline | exportfs: Release the get_name() directory file synchronously |
|  | CVE-2026-99380 | `83d0d5e0ca22` | mainline | smb: client: validate NT transaction response layout and offsets |
|  | CVE-2026-99908 | `e389ae428847` | mainline | tick/nohz: Reevaluate the tick for kicks flushed outside hardirq |
|  | CVE-2026-143203 | `8c011697f76a` | mainline | tcp: do not resurrect a former listener with SO_ATTACH_REUSEPORT_[CE]BPF |
|  | CVE-2024-27080 | `978b63f7464a` | stable-list | btrfs: fix race when detecting delalloc ranges during fiemap |
|  | CVE-2024-40965 | `4268254a3948` | stable-list | i2c: lpi2c: Avoid calling clk_get_rate during transfer |
|  | CVE-2024-40965 | `—` | claude | i2c: lpi2c: lock the peripheral clock rate in probe |
|  | CVE-2025-39981 | `302a1f674c00` | stable-list | Bluetooth: MGMT: Fix possible UAFs |
|  | CVE-2025-39981 | `e8785404de06` | claude | Bluetooth: MGMT: fix crash in set_mesh_sync and |
|  | CVE-2025-39981 | `1b9c17fd0a7f` | claude | Bluetooth: MGMT: Fix memory leak in set_ssp_complete |
|  | CVE-2025-39981 | `17f89341cb42` | claude | Bluetooth: MGMT: Fix list corruption and UAF in command |
|  | CVE-2025-39981 | `5f5fa4cd35f7` | claude | Bluetooth: MGMT: Fix dangling pointer on |
|  | CVE-2025-68304 | `79a2d4678ba9` | stable-list | Bluetooth: hci_core: lookup hci_conn on RX path on protocol side |
|  | CVE-2026-46130 | `430a05cb926f` | stable-list | dm-verity-fec: fix reading parity bytes split across blocks (take 3) |
|  | CVE-2026-64109 | `be309f8eae8b` | stable-list | af_unix: Fix UAF read of tail->len in unix_stream_data_wait() |
|  | CVE-2026-80670 | `afa4363a91a1` | claude | perf stat: Introduce perf_env__get_cpu_topology() to guard |
|  | CVE-2026-80670 | `5484b43a0ec8` | stable-list | perf tools: Use perf_env__get_cpu_topology() in machine__resolve() |
|  | CVE-2026-80999 | `fb58b6a696b3` | stable-list | net: dsa: realtek: use gpiod_set_value_cansleep for reset GPIO |
|  | CVE-2026-80999 | `—` | claude | net: dsa: realtek: use gpiod_set_value_cansleep() in remove |
|  | CVE-2026-93216 | `90f095b816e2` | stable-list | mm/page_owner: use memcg_data snapshot to avoid TOCTOU in print_page_owner_memcg() |
|  | CVE-2026-98509 | `e4812ab8e6b1` | stable-list | drm/virtio: Refactor and optimize job submission code path |
|  | CVE-2026-98509 | `b74aad23d99b` | claude | drm/virtio: fix memory leak of fence event on execbuffer |
|  | CVE-2026-98924 | `3bc4e4410830` | claude | vfs: Remove unnecessary list_for_each_entry_safe() from |
|  | CVE-2026-98924 | `7459c0218742` | stable-list | fs: avoid repeated scans in evict_inodes() |
|  | CVE-2026-99342 | `eacdb76c5f04` | stable-list | KVM: x86/xen: Enforce 4-byte alignment of vcpu_info registration |
|  | CVE-2026-99360 | `14996e662f3b` | stable-list | NFSD: Set nn->cld_net before registering the cld pipe |
|  | CVE-2024-35808 | `cd32b27a66db` | claude | md/dm-raid: don't call md_reap_sync_thread() directly |
|  | CVE-2024-27079 | `81e921fd3216` | claude | iommu/vt-d: Fix NULL domain on device release |
|  | CVE-2024-27079 | `42662d19839f` | claude | iommu/vt-d: Skip dev-iotlb flush for inaccessible PCIe device |
|  | CVE-2024-27079 | `f46452c3df7a` | claude | iommu/vt-d: Clear Present bit before tearing down |
|  | CVE-2024-36949 | `d06af584be5a` | claude | amd/amdkfd: sync all devices to wait all processes being evicted |
|  | CVE-2024-42162 | `af9bcf910b1f` | claude | gve: Account for stopped queues when reading NIC stats |
|  | CVE-2024-39508 | `8a565304927f` | claude | io_uring/io-wq: Use set_bit() and test_bit() at worker->flags |
|  | CVE-2024-42317 | `d659b715e94a` | claude | mm/huge_memory: avoid PMD-size page cache if needed |
|  | CVE-2024-45015 | `—` | claude | drm/msm/disp/dpu: use atomic enable/disable callbacks for encoder functions |
|  | CVE-2024-45015 | `aedf02e46eb5` | claude | drm/msm/dpu: move dpu_encoder's connector assignment to atomic_enable() |
|  | CVE-2024-47691 | `c7f114d864ac` | claude | f2fs: fix to avoid use-after-free in f2fs_stop_gc_thread() |
|  | CVE-2024-56544 | `1c0844c6184e` | claude | udmabuf: change folios array from kmalloc to kvmalloc |
|  | CVE-2024-50028 | `a42a5839f400` | claude | thermal: core: Reference count the zone in thermal_zone_get_by_id() |
|  | CVE-2024-50028 | `—` | claude | thermal: netlink: check that the zone is registered |
|  | CVE-2024-50166 | `—` | claude | fsl/fman: Save device references taken in mac_probe() |
|  | CVE-2024-50166 | `1dec67e0d9fb` | claude | fsl/fman: Fix refcount handling of fman-related devices |
|  | CVE-2024-53219 | `41748675c0bf` | claude | virtiofs: use pages instead of pointer for kernel direct IO |
|  | CVE-2024-53219 | `—` | claude | mm/vmalloc: export is_vmalloc_or_module_addr() |
|  | CVE-2024-53079 | `f8f931bba0f9` | claude | mm/thp: fix deferred split unqueue naming and locking |
|  | CVE-2024-57809 | `—` | claude | PCI: imx6: Save and restore root port MSI control in suspend and resume |
|  | CVE-2024-57809 | `0a726f542d7c` | claude | PCI: imx6: Fix suspend/resume support on i.MX6QDL |
|  | CVE-2024-58237 | `—` | claude | bpf: refactor bpf_helper_changes_pkt_data to use helper number |
|  | CVE-2024-58237 | `1a4607ffba35` | claude | bpf: consider that tail calls invalidate packet pointers |
|  | CVE-2024-58237 | `e3245f899043` | claude | bpf: properly verify tail call behavior |
|  | CVE-2024-53687 | `b3431a8bb336` | claude | riscv: Fix IPIs usage in kfence_protect_page() |
|  | CVE-2024-57857 | `16b87037b488` | claude | RDMA/siw: Remove direct link to net_device |
|  | CVE-2025-21693 | `12dcb0ef5406` | claude | mm: zswap: properly synchronize freeing resources during CPU hotunplug |
|  | CVE-2025-21693 | `779b9955f643` | claude | mm: zswap: move allocations during CPU init outside the lock |
|  | CVE-2025-21693 | `c11bcbc0a517` | claude | mm: zswap: fix crypto_free_acomp() deadlock in zswap_cpu_comp_dead() |
|  | CVE-2025-21693 | `590b13669b81` | claude | mm/zswap: fix error pointer free in zswap_cpu_comp_prepare() |
|  | CVE-2024-58089 | `72dad8e377af` | claude | btrfs: fix double accounting race when btrfs_run_delalloc_range() failed |
|  | CVE-2025-21817 | `7c0be4ead1f8` | claude | block: mark GFP_NOIO around sysfs ->store() |
|  | CVE-2025-21825 | `58f038e6d209` | claude | bpf: Cancel the running bpf_timer through kworker for PREEMPT_RT |
|  | CVE-2025-23133 | `—` | claude | wifi: cfg80211: call reg_notifier for self managed wiphy from driver hint |
|  | CVE-2025-23133 | `933ab187e679` | claude | wifi: ath11k: update channel list in reg notifier instead reg worker |
|  | CVE-2025-38039 | `689805dcc474` | claude | net/mlx5e: Avoid WARN_ON when configuring MQPRIO with HTB offload enabled |
|  | CVE-2025-23132 | `eb85c2410d6f` | claude | f2fs: quota: fix to avoid warning in dquot_writeback_dquots() |
|  | CVE-2025-23130 | `48ea8b200414` | claude | f2fs: fix to avoid panic once fallocation fails for pinfile |
|  | CVE-2025-22125 | `e879a0d9cb08` | claude | md/raid1,raid10: don't ignore IO flags |
|  | CVE-2025-22125 | `—` | claude | md/raid1: fix data lost for writemostly rdev |
|  | CVE-2025-22125 | `9f346f7d4ea7` | claude | md/raid1,raid10: don't handle IO error for REQ_RAHEAD and REQ_NOWAIT |
|  | CVE-2025-22125 | `5fa31c499281` | claude | md/raid1,raid10: strip REQ_NOWAIT from member bios |
|  | CVE-2025-21976 | `—` | claude | fbdev: hyperv_fb: Simplify hvfb_putmem |
|  | CVE-2025-21976 | `ea2f45ab0e53` | claude | fbdev: hyperv_fb: Allow graceful removal of framebuffer |
|  | CVE-2025-22113 | `5a02a6204ca3` | claude | ext4: define ext4_journal_destroy wrapper |
|  | CVE-2025-22113 | `ce2f26e73783` | claude | ext4: avoid journaling sb update on error if journal is destroying |
|  | CVE-2025-37834 | `5f5ee52d4f58` | claude | mm/hwpoison: introduce folio_contain_hwpoisoned_page() helper |
|  | CVE-2025-37834 | `1b0449544c64` | claude | mm/vmscan: don't try to reclaim hwpoison folio |
|  | CVE-2025-37834 | `—` | claude | mm/vmscan: fix hwpoisoned large folio handling in shrink_folio_list |
|  | CVE-2025-38426 | `5df0d6addb7e` | claude | drm/amdgpu: Add basic validation for RAS header |
|  | CVE-2025-37776 | `d1c189c6cb8b` | claude | ksmbd: use rwsem instead of rwlock for lease break |
|  | CVE-2025-37776 | `18b4fac5ef17` | claude | ksmbd: fix use-after-free in smb_break_all_levII_oplock() |
|  | CVE-2025-37777 | `21a4e47578d4` | claude | ksmbd: fix use-after-free in __smb2_lease_break_noti() |
|  | CVE-2025-37777 | `a89f5fae998b` | claude | ksmbd: add free_transport ops in ksmbd connection |
|  | CVE-2025-37800 | `04d3e5461c1f` | claude | driver core: introduce device_set_driver() helper |
|  | CVE-2025-37800 | `18daa52418e7` | claude | driver core: fix potential NULL pointer dereference in dev_uevent() |
|  | CVE-2025-38264 | `—` | claude | llist: add interface to check if a node is on a list. |
|  | CVE-2025-38264 | `0bf04c874fcb` | claude | nvme-tcp: sanitize request list handling |
|  | CVE-2025-39746 | `c256a94d1b1b` | claude | wifi: ath10k: shutdown driver when hardware is unreliable |
|  | CVE-2025-39746 | `f35a07a4842a` | claude | wifi: ath10k: move recovery check logic into a new work |
|  | CVE-2025-39746 | `54a5b38e4396` | claude | wifi: ath10k: skip WMI and beacon transmission when device is |
|  | CVE-2025-38449 | `5307dce878d4` | claude | drm/gem: Acquire references on GEM handles for framebuffers |
|  | CVE-2025-38449 | `f6bfc9afc751` | claude | drm/framebuffer: Acquire internal references on GEM handles |
|  | CVE-2024-57975 | `c2b47df81c8e` | claude | btrfs: do proper folio cleanup when run_delalloc_nocow() failed |
|  | CVE-2024-53218 | `7b0033dbc483` | claude | f2fs: fix race in concurrent f2fs_stop_gc_thread |
|  | CVE-2024-58098 | `51081a3f25c7` | claude | bpf: track changes_pkt_data property for global functions |
|  | CVE-2024-57795 | `2ac5415022d1` | claude | RDMA/rxe: Remove the direct link to net_device |
|  | CVE-2024-57795 | `8ce2eb9dfac8` | claude | RDMA/rxe: Fix the failure of ibv_query_device() and ibv_query_device_ex() tests |
|  | CVE-2025-39732 | `65c12b104cb9` | claude | wifi: ath11k: fix sleeping-in-atomic in ath11k_mac_op_set_bitrate_mask() |
|  | CVE-2025-39789 | `3d9eb180fbe8` | claude | crypto: x86/aegis - Add missing error checks |
|  | CVE-2025-38716 | `736a0516a162` | claude | hfs: fix general protection fault in hfs_find_init() |
|  | CVE-2025-38585 | `ee4cf798202d` | claude | staging: media: atomisp: Fix stack buffer overflow in gmin_get_var_int() |
|  | CVE-2025-39940 | `1071d560afb4` | claude | dm-stripe: fix a possible integer overflow |
|  | CVE-2025-38717 | `52565a935213` | mainline | net: kcm: Fix race condition in kcm_unattach() |
|  | CVE-2025-39990 | `e4414b01c1cd` | claude | bpf: Check the helper function is valid in get_helper_proto |
|  | CVE-2025-40025 | `c18ecd99e0c7` | claude | f2fs: fix to do sanity check on node footer for non inode dnode |
|  | CVE-2025-39965 | `cd8ae32e4e46` | claude | xfrm: xfrm_alloc_spi shouldn't use 0 as SPI |
|  | CVE-2025-39927 | `15f519e9f883` | claude | ceph: fix race condition validating r_parent before applying state |
|  | CVE-2025-39947 | `6b4be64fd9fe` | claude | net/mlx5e: Harden uplink netdev access against device unbind |
|  | CVE-2025-40333 | `23361bd54966` | claude | f2fs: fix infinite loop in __insert_extent_tree() |
|  | CVE-2025-39961 | `1e56310b40fd` | claude | iommu/amd/pgtbl: Fix possible race while increase page table level |
|  | CVE-2025-40355 | `c7fbb8218b4a` | claude | sysfs: check visibility before changing group attribute ownership |
|  | CVE-2025-40303 | `2618849f31e7` | claude | btrfs: ensure no dirty metadata is written back for an fs with errors |
|  | CVE-2025-68334 | `db4a3f0fbedb` | claude | platform/x86/amd/pmc: Add support for Van Gogh SoC |
|  | CVE-2025-68296 | `eb76d0f55535` | claude | drm, fbcon, vga_switcheroo: Avoid race condition in fbcon setup |
|  | CVE-2025-71065 | `ca8b201f2854` | claude | f2fs: fix to avoid potential deadlock |
|  | CVE-2025-71160 | `—` | claude | netfilter: nf_tables: remove redundant chain validation on register store |
|  | CVE-2025-71160 | `8e1a1bc4f5a4` | claude | netfilter: nf_tables: avoid chain re-validation if possible |
|  | CVE-2025-71272 | `1f4c9d8a1021` | claude | most: core: fix resource leak in most_register_interface error paths |
|  | CVE-2026-43172 | `58192b9ce09b` | claude | wifi: iwlwifi: fix 22000 series SMEM parsing |
|  | CVE-2026-43309 | `55dcfdf8af9c` | claude | dm raid: use proper md_ro_state enumerators |
|  | CVE-2026-43309 | `cefcb9297fbd` | claude | md raid: fix hang when stopping arrays with metadata through dm-raid |
|  | CVE-2026-31537 | `34abd408c8ba` | claude | smb: server: make use of smbdirect_socket.send_io.bcredits |
|  | CVE-2026-31537 | `84ff995ae826` | claude | smb: server: avoid double-free in smb_direct_free_sendmsg |
|  | CVE-2026-23239 | `e1512c1db9e8` | claude | espintcp: Fix race condition in espintcp_close() |
|  | CVE-2026-23346 | `—` | claude | mm/ioremap: define generic_ioremap_prot() and generic_iounmap() |
|  | CVE-2026-23346 | `—` | claude | mm: ioremap: allow ARCH to have its own ioremap method definition |
|  | CVE-2026-23346 | `—` | claude | arm64 : mm: add wrapper function ioremap_prot() |
|  | CVE-2026-23346 | `f6bf47ab32e0` | claude | arm64: io: Rename ioremap_prot() to __ioremap_prot() |
|  | CVE-2026-23346 | `8f098037139b` | claude | arm64: io: Extract user memory type in ioremap_prot() |
|  | CVE-2026-23346 | `bb756b11ad63` | claude | arm64: io: Reject non-user protection in ioremap_prot() |
|  | CVE-2026-23355 | `aac9b27f7c1f` | claude | ata: libata: cancel pending work after clearing deferred_qc |
|  | CVE-2026-46014 | `3700f0788da6` | claude | KVM: SVM: Add missing save/restore handling of LBR MSRs |
|  | CVE-2026-23393 | `3715a0085531` | mainline | bridge: cfm: Fix race condition in peer_mep deletion |
|  | CVE-2026-43409 | `—` | claude | kprobe/ftrace: bail out if ftrace was killed |
|  | CVE-2026-43409 | `—` | claude | kprobe/ftrace: fix build error due to bad function definition |
|  | CVE-2026-43409 | `e113f0b46d19` | claude | kprobes: avoid crash when rmmod/insmod after ftrace killed |
|  | CVE-2026-23035 | `4ef8512e1427` | claude | net/mlx5e: Pass netdev to mlx5e_destroy_netdev instead of priv |
|  | CVE-2026-53106 | `350de5b8a9be` | claude | bpf: Do not allow deleting local storage in NMI |
|  | CVE-2026-23265 | `50ac3ecd8e05` | claude | f2fs: fix to do sanity check on node footer in {read,write}_end_io |
|  | CVE-2026-23265 | `7b9161a605e9` | claude | f2fs: fix to avoid uninit-value access in |
|  | CVE-2026-43317 | `2c198c272f9c` | claude | most: core: fix leak on early registration failure |
|  | CVE-2026-46068 | `adb3faf2db1a` | claude | crypto: nx - fix bounce buffer leaks in nx842_crypto_{alloc,free}_ctx |
|  | CVE-2026-31444 | `48623ec358c1` | claude | ksmbd: fix use-after-free and NULL deref in smb_grant_oplock() |
|  | CVE-2026-22996 | `123eda2e5b16` | claude | net/mlx5e: Don't store mlx5e_priv in mlx5e_dev devlink priv |
|  | CVE-2026-22996 | `—` | claude | net/mlx5e: unregister the devlink port with mdev from |
|  | CVE-2026-43053 | `—` | claude | xfs: only assert new size for datafork during truncate extents |
|  | CVE-2026-43053 | `—` | claude | xfs: factor out xfs_attr3_node_entry_remove |
|  | CVE-2026-43053 | `—` | claude | xfs: factor out xfs_attr3_leaf_init |
|  | CVE-2026-43053 | `b854e1c4eff3` | claude | xfs: close crash window in attr dabtree inactivation |
|  | CVE-2026-31487 | `cb3d1049f4ea` | claude | driver core: generalize driver_override in struct device |
|  | CVE-2026-31487 | `cc34d77dd487` | claude | spi: use generic driver_override infrastructure |
|  | CVE-2026-31777 | `277c6960d4dd` | claude | ALSA: ctxfi: Check the error for index mapping |
|  | CVE-2026-23000 | `4dadc4077e3f` | claude | net/mlx5e: Fix crash on profile change rollback failure |
|  | CVE-2026-43073 | `3639a535587d` | claude | x86: move stac/clac from user copy routines into callers |
|  | CVE-2026-43073 | `—` | claude | x86: remove 'zerorest' argument from __copy_user_nocache() |
|  | CVE-2026-43073 | `d187a86de793` | claude | x86-64: rename misleadingly named '__copy_user_nocache()' function |
|  | CVE-2026-31692 | `7b735ef81286` | claude | rtnetlink: add missing netlink_ns_capable() check for peer netns |
|  | CVE-2026-31579 | `60a25ef8dacb` | claude | wireguard: device: use exit_rtnl callback instead of manual rtnl_lock in pre_exit |
|  | CVE-2026-63858 | `10f79dbd7719` | claude | netfilter: nf_tables: add hook transactions for device deletions |
|  | CVE-2026-46153 | `fc69decc811b` | claude | 8021q: use RCU for egress QoS mappings |
|  | CVE-2026-46153 | `7dddc74af369` | claude | 8021q: delete cleared egress QoS mappings |
|  | CVE-2026-98916 | `55308cee9c21` | claude | wifi: nl80211: check link is beaconing for color change |
|  | CVE-2026-64078 | `527d6931473b` | claude | netfilter: x_tables: add and use xt_unregister_table_pre_exit |
|  | CVE-2026-64078 | `b4597d5fd7d2` | claude | netfilter: x_tables: add and use xtables_unregister_table_exit |
|  | CVE-2026-53179 | `514ab9836459` | claude | staging: rtl8723bs: fix buffer over-read in rtw_update_protection |
|  | CVE-2026-97499 | `f37bc31447c0` | claude | coresight: perf: Retrieve path and source from event data |
|  | CVE-2026-97496 | `7ef144458f48` | claude | drm/amdkfd: Fix OOB memory exposure in get_wave_state() |
|  | CVE-2026-98914 | `27ef1795bc4e` | claude | drm/amdgpu: cap ATOM command table nesting depth |
|  | CVE-2026-53091 | `—` | claude | net: do not use skb_mac_header() in qdisc_pkt_len_init() |
|  | CVE-2026-53091 | `—` | claude | net: account for encap headers in qdisc pkt len |
|  | CVE-2026-53091 | `7fb4c1967011` | claude | net: pull headers in qdisc_pkt_len_segs_init() |
|  | CVE-2026-53091 | `28a57fb2c5df` | claude | net: iptunnel: fix stale transport header during tunnel decapsulation |
|  | CVE-2026-53091 | `fa90a3145c03` | claude | xfrm: Don't clobber inner headers when already set |
|  | CVE-2026-53115 | `6c8dfb036273` | claude | bus: fsl-mc: use generic driver_override infrastructure |
|  | CVE-2026-53118 | `85bb534ff12a` | claude | vdpa: use generic driver_override infrastructure |
|  | CVE-2026-53117 | `ac4d8bb6e2e1` | claude | s390/cio: use generic driver_override infrastructure |
|  | CVE-2026-53120 | `10a4206a2401` | claude | PCI: use generic driver_override infrastructure |
|  | CVE-2026-64079 | `8e72510db9fa` | claude | netfilter: x_tables: allow initial table replace without emitting audit log message |
|  | CVE-2026-64079 | `b62eb8dcf2c4` | claude | netfilter: x_tables: allocate hook ops while under mutex |
|  | CVE-2026-64001 | `4cc54bdd54b3` | claude | ALSA: pcm: oss: Fix setup list UAF on proc write error |
|  | CVE-2026-64241 | `950007767823` | claude | gpio: rockchip: teardown bugs and resource leaks |
|  | CVE-2026-80676 | `331d8900121a` | claude | Drivers: hv: vmbus: use generic driver_override infrastructure |
|  | CVE-2026-97424 | `e3829992dd9f` | claude | drm/amdgpu/ras: add ras_suspend callback and use it for cp_ecc_error_irq |
|  | CVE-2026-63805 | `4e67f504ee9d` | claude | crypto: nx - fix nx_crypto_ctx_exit argument |
|  | CVE-2026-98906 | `aa97f11a76e5` | claude | net: lan966x: restore RX state on reload failure |
|  | CVE-2026-98906 | `59c3d55a946c` | claude | net: lan966x: fix use-after-free and leak in |
|  | CVE-2026-72469 | `af9b65b29af3` | claude | xprtrdma: Fix ep kref imbalance on ADDR_CHANGE |
|  | CVE-2026-74272 | `4dd86ca99ffc` | claude | cxl/region: Resolve region deletion races |
|  | CVE-2026-72454 | `650716f23eac` | claude | i3c: mipi-i3c-hci: Fix race in i3c_hci_addr_to_dev() |
|  | CVE-2026-98903 | `5ccea7eacb77` | claude | mailbox: imx: Add a channel shutdown field |
|  | CVE-2026-98904 | `1f602619e408` | claude | mailbox: imx: Use devm_pm_runtime_enable() |
|  | CVE-2026-63819 | `8712353ed80f` | claude | f2fs: fix to do sanity check on f2fs_get_node_folio_ra() |
|  | CVE-2026-98901 | `5015191096db` | claude | ksmbd: fix lease break and ack state handling |
|  | CVE-2026-64513 | `c7722e5e1dae` | claude | KVM: x86: Move update_cr8_intercept() to lapic.c |
|  | CVE-2026-64513 | `bb365a506b1e` | claude | KVM: x86: Unconditionally recompute CR8 intercept on PPR update |
|  | CVE-2026-89899 | `0fbd5c232702` | mainline | media: cec: disable delayed work before freeing an interrupted transmit |
|  | CVE-2026-72397 | `828cd614e2af` | claude | hwmon: (pmbus/core) honor vrm_version in pmbus_data2reg_vid() |
|  | CVE-2026-98937 | `a4573a3838ae` | claude | perf/core: Check kernel access when kernel callchains are requested |
|  | CVE-2026-93154 | `097f50384e18` | claude | RDMA/irdma: Deduplicate the irdma_del_memlist logic |
|  | CVE-2026-93154 | `a7d0a6b58256` | claude | RDMA/irdma: Add a refcount to track user ring MR associations |
|  | CVE-2026-93154 | `971e99623ed7` | claude | RDMA/irdma: Add irdma_cq fields to track pbl allocations |
|  | CVE-2026-93154 | `f67d8a08f60c` | claude | RDMA/irdma: Add refcounting to user ring MRs |
|  | CVE-2026-68470 | `57d503ce32ec` | claude | wifi: mac80211: validate extension-frame layout before RX |
|  | CVE-2026-89722 | `dc76258d0132` | claude | PCI/sysfs: Fix out-of-bounds read in pci_write_legacy_io() |
|  | CVE-2026-93099 | `2566b5cd6a27` | claude | fs/resctrl: Fix UAF from worker threads when domains are removed |
|  | CVE-2026-93799 | `6aa77efaea9e` | claude | wifi: iwlwifi: mvm: validate sta_id in BA window status notif |
|  | CVE-2026-93091 | `8e49055d0d49` | claude | firmware: arm_scmi: Quiesce notifications before teardown |
|  | CVE-2026-98926 | `8fa813b7fd1e` | claude | drm/amd/display: Remove sink usage from DPMS |
|  | CVE-2026-98815 | `—` | claude | nvme: add nvme_get_ns_head() |
|  | CVE-2026-98815 | `9952f3882ecb` | claude | nvme: fix cdev lifetime |
|  | CVE-2026-93047 | `fa98563ab00d` | claude | drm/v3d: Associate BOs with every job that accesses them |
|  | CVE-2026-92499 | `bc4b7b0414c3` | claude | ext4: validate readdir offset before accessing dirent |
|  | CVE-2026-92500 | `7edbb323bab2` | claude | ext4: use fsdata to track inline data write state and fix race |
|  | CVE-2026-92493 | `8d31bb145164` | claude | cpufreq: amd-pstate-ut: Skip tests when amd-pstate driver is not active |
|  | CVE-2026-74536 | `ce57442a3792` | claude | Bluetooth: ISO: fix leaking sk after socket release |
|  | CVE-2026-90379 | `915672c5ae32` | claude | wifi: mt76: mt7921: Add PCIe AER handler support to prevent system crash |
|  | CVE-2026-90359 | `c48796aa6c39` | claude | bpf: Reject >8 byte return values on return-reading trampoline paths |
|  | CVE-2026-74653 | `142341547127` | claude | serial: 8250_of: clear stuck empty-FIFO RX-timeout on LPC32xx |
|  | CVE-2026-90321 | `8914a3330b72` | claude | ocfs2: validate inline xattrs during inode block validation |
|  | CVE-2026-80556 | `c125ee35a49a` | claude | mmc: atmel-mci: Fix use-after-free in atmci_remove due to race condition |
|  | CVE-2026-72324 | `—` | claude | genirq/generic_chip: Introduce irq_domain_{alloc,remove}_generic_chips() |
|  | CVE-2026-72324 | `b11c513ad943` | claude | gpio: mvebu: free generic chips on unbind |
|  | CVE-2026-53226 | `1c1e0fc88d6e` | claude | gpio: rockchip: fix generic IRQ chip leak on remove |
|  | CVE-2026-90320 | `2cf82b46d5e4` | claude | ocfs2: validate external xattr entries when reading metadata |
|  | CVE-2026-74592 | `b80bed5c871a` | claude | ima: Instantiate file_truncate and path_truncate hooks |
|  | CVE-2026-90315 | `747b9bbbbdfd` | claude | PCI/sysfs: Add lockdown checks to legacy I/O and memory handlers |
|  | CVE-2026-74677 | `fde39b8a5217` | claude | net: usb: ipheth: fix carrier_work UAF on disconnect |
|  | CVE-2026-80728 | `b96c529cd255` | claude | Revert "drm/amdgpu: fix aperture mapping leak" |
|  | CVE-2026-89913 | `f5b8f203bfc0` | claude | KVM: arm64: vgic-v3: take an LPI reference in vgic_v3_save_pending_tables |
|  | CVE-2026-74753 | `fa091f46c383` | claude | perf: Reject exited events as group leaders |
|  | CVE-2026-89938 | `be61c8c62526` | claude | iio: chemical: atlas-sensor: use iio_trigger_poll_nested() to fix remove UAF |
|  | CVE-2026-80580 | `d15d51fb26e8` | claude | fbdev: bound mode sysfs output to the sysfs buffer |
|  | CVE-2026-89675 | `62c0f6eaf050` | claude | nfsd: fix UAF in async copy cancel and shutdown |
|  | CVE-2026-89708 | `01c5d5f58a5d` | claude | nfsd: RCU-protect cl_cb_session to fix use-after-free on session teardown |
|  | CVE-2026-98156 | `6a736d2f9d0c` | claude | drm/virtio: use the DMA API for resource backing on Xen |
|  | CVE-2026-100072 | `a9ba4dd2f18b` | claude | ACPI: platform: Use acpi_bus_get_primary_device() |
|  | CVE-2026-80920 | `cd305ee3633a` | claude | io_uring: defer eventfd signaling when queued from a wakeup handler |
|  | CVE-2026-90154 | `c50e628122ae` | claude | ksmbd: scope session state changes to bound connections |
|  | CVE-2026-90119 | `d736eba9c453` | claude | ALSA: ice1712: Fix the card leak at probe error with the auto-cleanup |
|  | CVE-2026-90119 | `e6229c0402ea` | claude | ALSA: ice1712: Fix the error handling via auto-cleanup at |
|  | CVE-2026-98148 | `cb732d027aa1` | claude | drm/gud: validate GUD_ROTATION_0 is present in supported rotations |
|  | CVE-2026-89637 | `730d0bb19507` | claude | smb: client: fix UAF and buffer leak in cifs_check_trans2() for malformed secondary T2 |
|  | CVE-2026-98142 | `92312d333bf7` | claude | drm/cirrus-qemu: Validate BAR0 size during probe |
|  | CVE-2026-98131 | `a5d946466a95` | claude | net: stmmac: fix dma mapping leak in stmmac_tso_xmit() |
|  | CVE-2026-98127 | `1519dc88c87f` | claude | smb/client: validate new EOF for insert range |
|  | CVE-2026-98111 | `a086c0892969` | claude | Bluetooth: btintel: validate version TLV value lengths |
|  | CVE-2026-98107 | `56c2b5831d39` | claude | Bluetooth: L2CAP: fix out-of-bounds write in l2cap_ecred_connect |
|  | CVE-2026-98103 | `2987ee196c88` | claude | igmp: convert struct ip_sf_list to RCU |
|  | CVE-2026-98099 | `0c8f56c583c3` | claude | ipv6: mcast: use rcu_assign_pointer() for __rcu list updates |
|  | CVE-2026-98097 | `81c600c26302` | claude | tipc: Dont send random pad bytes in RESET/ACTIVATE messages |
|  | CVE-2026-98087 | `dae5c0292080` | claude | sched/rt,dl: Skip migrate-disabled tasks when picking a push candidate |
|  | CVE-2026-97600 | `ff5891b266a7` | mainline | ieee802154: cc2520: fix FIFOP work use-after-free |
|  | CVE-2026-97565 | `e6142a8bfc23` | claude | smb: client: reject short READ responses in CIFSSMBRead() |
|  | CVE-2026-98079 | `2acb9f3d1cc8` | claude | btrfs: zstd: fix lost wakeup when waiting for a workspace |
|  | CVE-2026-98073 | `debac3a20dec` | claude | net: Remove conflicting altnames for dying netns in __dev_change_net_namespace(). |
|  | CVE-2026-98056 | `4ed7f3d7d435` | claude | nvme: remove stale namespaces by NSID range during scan |
|  | CVE-2026-98041 | `e51179a4e098` | claude | bpf: Don't predict JMP32 pointer vs zero comparisons |
|  | CVE-2026-98033 | `b90c5d770dad` | claude | bpf: Preserve inner map identity in callback frames |
|  | CVE-2026-98034 | `ecdc5043794c` | claude | bpf: Mark NULL kptr stores precise |
|  | CVE-2026-98026 | `4b772869a1e5` | claude | net: bridge: mcast: properly convert mglist to rcu |
|  | CVE-2026-98021 | `1aa9e143bf51` | claude | net: reject oversized tx_queue_len at netlink parse time |
|  | CVE-2026-98019 | `1a3a10b030c9` | claude | bpf: mark a NULL call argument precise |
|  | CVE-2026-98003 | `00a7dd64888d` | claude | iommu/amd: Do not reallocate GA log buffers on resume |
|  | CVE-2026-97992 | `62be4e3e5f5f` | claude | vhost-vdpa: protect config_ctx from being freed under the config callback |
|  | CVE-2026-97994 | `ccb1dc7c527f` | claude | vhost/vdpa: reject VRING_NUM larger than device max |
|  | CVE-2026-98101 | `c073d1b070f1` | claude | ipv6: mcast: use copy-on-write RCU updates in ip6_mc_source() |
|  | CVE-2026-98102 | `93b49239840b` | claude | ipv6: mcast: fix RCU list diversion in ip6_mc_del1_src() |
|  | CVE-2026-98043 | `67b529f521a6` | claude | bpf: Don't infer non-NULL from a pointer with an unbounded offset |
|  | CVE-2026-80785 | `061db6b7a910` | claude | fbdev: serialize mode sysfs access with lock_fb_info() |
|  | CVE-2026-97563 | `5be5bdda5863` | claude | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-97997 | `75d276e5bb68` | claude | virtio_ring: fix stale descriptor flags after a failed packed add |
|  | CVE-2026-97990 | `0d195797a80b` | claude | vdpa_sim_net: check TX pull result before RX copy |
|  | CVE-2026-97988 | `e4f4761879a2` | claude | vhost: invalidate vring access on IOTLB transitions |
|  | CVE-2026-97989 | `fa2c25b4add5` | claude | vduse: validate virtqueue alignment |
|  | CVE-2026-98394 | `6e5ee08eb585` | claude | af_unix: Return immediately when manage_oob() returns NULL for 0-length buffer. |
|  | CVE-2026-97984 | `0ae10b6be49b` | claude | net: ipv6: Fix UDP length overflow with PMTU discover and big MTU |
|  | CVE-2026-98393 | `b83641e0ab8b` | claude | net: ipv4: Fix UDP length overflow with PMTU discover and big MTU |
|  | CVE-2026-97978 | `b8bf9bfda5f6` | claude | eth: ice: don't dereference pointers from TP_printk() |
|  | CVE-2026-98341 | `dab68a74e90b` | claude | wifi: cfg80211: don't free driver-owned scan requests |
|  | CVE-2026-98337 | `733f0fde9539` | claude | wifi: mac80211: don't start a ROC while scanning |
|  | CVE-2026-98338 | `708f9d43d6a2` | claude | wifi: cfg80211: ibss: ref BSS entry for joined event |
|  | CVE-2026-98333 | `78183e833195` | claude | wifi: mac80211: reset the LED state when ifup fails |
|  | CVE-2026-98334 | `3f28551d0241` | claude | wifi: mac80211: reset state when starting AP fails |
|  | CVE-2026-98425 | `a7491b7efbd9` | claude | wifi: mac80211: don't warn when an IBSS has no channel to |
|  | CVE-2026-98330 | `4635b1a1c1d6` | claude | wifi: cfg80211: get the wiphy out of a dying network namespace |
|  | CVE-2026-98332 | `6f0a100df853` | claude | wifi: mac80211: only operate on TDLS peers in the TDLS code |
|  | CVE-2026-98327 | `860134b3af77` | claude | wifi: mac80211: mesh: reset the CSA state when leaving |
|  | CVE-2026-97965 | `be83178bfc44` | claude | vxlan: initialize _md in vxlan_xmit_one() |
|  | CVE-2026-98180 | `ecec875a6c33` | claude | dma-fence: Add helpers for accessing driver and timeline name |
|  | CVE-2026-98180 | `68ff0e07f9b3` | claude | sync_file: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `5cc809d62b8c` | claude | drm/i915: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `ad10976d6cf0` | claude | sync_file: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `4d2f8bc628ce` | claude | drm/i915: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `506aa8b02a8d` | claude | dma-fence: Add safe access helpers and document the rules |
|  | CVE-2026-98180 | `033559473dd3` | claude | dma-fence: Fix safe access wrapper to call timeline name |
|  | CVE-2026-98317 | `6d79b223ec44` | claude | neighbour: Enforce min/max to NDTPA_INTERVAL_PROBE_TIME_MS. |
|  | CVE-2026-98313 | `e249a6e2a130` | claude | drm/msm/dp: skip PUSH_IDLE when the link was never enabled |
|  | CVE-2026-98309 | `10021ef27310` | claude | drm/ast: Automatically clean up poll helper |
|  | CVE-2026-98309 | `073a30d75f30` | claude | drm/vc4: Use managed KMS polling to fix UAF on unbind |
|  | CVE-2026-98307 | `820b8cff81c7` | claude | wifi: ath11k: cleanup arsta in ath11k_mac_peer_cleanup_all() |
|  | CVE-2026-98304 | `23ca4ddc4fce` | claude | net: bcmgenet: restore the hardware filters on open |
|  | CVE-2026-98294 | `4e93c65f8782` | claude | Bluetooth: hci_qca: Do not write to the serial port after it is closed |
|  | CVE-2026-98286 | `c391a40f7188` | claude | drop_monitor: use timer_shutdown_sync() to prevent timer rearming during teardown |
|  | CVE-2026-98284 | `ceac0de741bf` | claude | netlink: do not free nlk->groups while lockless readers can use it |
|  | CVE-2026-98279 | `76bf149cd029` | claude | btrfs: handle lack of space when cleaning up verity items |
|  | CVE-2026-98634 | `b6ec0f797459` | claude | scsi: sd_zbc: Reject disks with too many zones |
|  | CVE-2026-98273 | `a5f7a5bb3b7f` | claude | x86/kprobes: Fix crash when probing CS CALL instructions |
|  | CVE-2026-98271 | `a5117e1eccac` | mainline | net: skbuff: do not leave stale header offsets after pskb_carve() |
|  | CVE-2026-98269 | `97fcd34aa9fd` | claude | btrfs: abort transaction on failure to update inode for hole punching and reflinking |
|  | CVE-2026-98628 | `261b61d3735b` | claude | bpf: Make post-verification instruction rewrites killable |
|  | CVE-2026-98620 | `310d1ac61a4d` | claude | net: ethernet: mtk_eth_soc: unregister net_devices in case of probe failure |
|  | CVE-2026-98829 | `5e4f3509793b` | claude | wifi: mac80211: drop oversized fragments to avoid extra_len overflow |
|  | CVE-2026-98827 | `aeaca27c1db3` | claude | wifi: ath9k_htc: bound TX aggregation to MAX_TX_BUF_SIZE |
|  | CVE-2026-98826 | `fcf0b58e976e` | claude | rtc: ac100: Fix clock provider use-after-free on probe failure |
|  | CVE-2026-98824 | `6bdcdb31318c` | claude | wifi: mac80211: validate TX status rate metadata |
|  | CVE-2026-98822 | `7f93ca31f7fd` | claude | wifi: mac80211: prevent AP VLAN tx from other interfaces |
|  | CVE-2026-98589 | `a6c1edfbe240` | claude | bpf: Reject pkt arguments in mutating subprogs |
|  | CVE-2026-98929 | `c2de369c5c5b` | claude | macsec: initialize SecY before registering the netdevice |
|  | CVE-2026-98565 | `c2cdef41e0b4` | claude | net: dsa: mt7530: fix NULL dereference on unbind of MT7531 and MT7621 |
|  | CVE-2026-98556 | `296c83b5ccc8` | claude | gve: DQO: reject TSO packets with an out of range MSS |
|  | CVE-2026-98816 | `ad139384ecdd` | claude | bpf: Fix overflow of jump offset in constant blinding |
|  | CVE-2026-98814 | `72ece656abd4` | claude | nvme: fix command effects log lifetime for multipath heads |
|  | CVE-2026-98558 | `06e3f54e8b22` | claude | net: flush skb_defer_nodes in dev_cpu_dead() |
|  | CVE-2026-98424 | `a41bd1938a9b` | claude | wifi: cfg80211: undo netns switch if renaming the wiphy fails |
|  | CVE-2026-98335 | `ac7472a24bd4` | claude | wifi: mac80211: abort chanswitch when leaving a mesh |
|  | CVE-2026-98932 | `eef3b67f9c67` | mainline | EDAC/altera: Fix use-after-free in error paths |
|  | CVE-2026-98737 | `8ed67535fdff` | claude | Bluetooth: hci_sync: Fix inquiry cache use-after-free |
|  | CVE-2026-98808 | `eb7b84af0ec5` | claude | net: systemport: Fix buffer overflow in bcm_sysport_get_stats() |
|  | CVE-2026-98807 | `04c824940d52` | claude | net/mlx5: Fix slab-out-of-bounds when handling team device events |
|  | CVE-2026-98801 | `37e02c42a00b` | claude | net: restrict SO_RESERVE_MEM to TCP sockets and cap max value |
|  | CVE-2026-98799 | `17637e1a581a` | claude | bpf: Skip detached progs in trampoline images that are still in use |
|  | CVE-2026-98797 | `ea4d4b5dddb5` | claude | net: cap skb->queue_mapping when the tx queue is picked |
|  | CVE-2026-98796 | `6f0c2c4f5e71` | claude | net: ethernet: mtk_eth_soc: allocate dummy netdev sooner |
|  | CVE-2026-98795 | `0d2c49915bc3` | claude | net: sparx5: skip ptp deinit if init was skipped |
|  | CVE-2026-98792 | `7c549fb7eecd` | claude | netfilter: flowtable: generalize pending status bit |
|  | CVE-2026-98972 | `e06b678e3b4e` | claude | cgroup/cpuset: Don't access cpuset_cgrp_subsys.root in is_in_v2_mode() |
|  | CVE-2026-99215 | `—` | claude | power: supply: Use power_supply_external_power_changed() in __power_supply_changed_work() |
|  | CVE-2026-99215 | `5b4bd13e0552` | claude | power: supply: core: prevent unregistering a power supply while a callback runs |
|  | CVE-2026-98957 | `916c484d29d8` | claude | wifi: mt76: mt7915: disable rx napi when removing device |
|  | CVE-2026-98954 | `44378d02c5aa` | claude | net: always dissect GSO packets in __virtio_net_hdr_to_skb() |
|  | CVE-2026-98471 | `93de2a6a4b91` | stable-list | KVM: SEV: Do cache maintenance on the source VM during intra-host migration |
|  | CVE-2026-98947 | `7c24a4e87e21` | claude | vsock: Fix memory leak in vmci_transport_recv_dgram_cb() |
|  | CVE-2026-98946 | `—` | claude | drm/vc4: Use devm_request_irq() for automatic cleanup |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | claude | drm/vc4: Disable the V3D interrupt across runtime suspend |
|  | CVE-2026-98975 | `d84d6c1a7f1e` | claude | xfs: stop exchanging reflink flags when exchanging mappings |
|  | CVE-2026-90389 | `bace2010dd7a` | claude | md: scope memalloc_noio to allocation critical sections |
|  | CVE-2026-90333 | `68c5c42567bc` | claude | dm-integrity: replace forgeable discard filler with a keyed sector marker |
|  | CVE-2026-90333 | `59e6f919d77d` | claude | dm-integrity: fix buffer overflow with keyed discard |
|  | CVE-2026-98718 | `973ea70393e8` | claude | KVM: SEV: Do cache maintenance on the source VM *before* clearing SEV state |
|  | CVE-2026-99211 | `8bf659bd54e1` | claude | netlink: reset skb headers before unicast and multicast filtering |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | claude | mm/khugepaged: write all dirty file folios when collapsing |
|  | CVE-2026-43137 | `16c589567a95` | claude | ASoC: SOF: Intel: hda: Fix NULL pointer dereference |
|  | CVE-2026-99191 | `b2936b4fd562` | claude | net/ipv6: Introduce payload_len helpers |
|  | CVE-2026-99191 | `8070ed578b6b` | claude | calipso: keep BIG TCP payload_len in calipso_skbuff_setattr() |
|  | CVE-2026-98067 | `82e664cf1219` | claude | erofs: disable LZ4 rolling decompression for now |
|  | CVE-2026-90237 | `6031487d4e27` | claude | netfilter: nf_conntrack_helper: dynamically allocate struct nf_conntrack_helper |
|  | CVE-2026-90237 | `fe97fd540a03` | claude | netfilter: nf_conntrack_pptp: move GRE specific cleanup to GRE tracker |
|  | CVE-2026-90237 | `ac46f3f35b6e` | claude | netfilter: nf_conntrack_helper: add refcounting from datapath |
|  | CVE-2026-90237 | `3679da4ad8be` | claude | netfilter: nft_ct: move custom expectation support to helper |
|  | CVE-2026-90227 | `b53d495c7f0d` | claude | nvme/ioctl: check SUBMIT_IO with nvme_cmd_allowed() |
|  | CVE-2026-74374 | `811545e0926d` | claude | md/raid1,raid10: fix error-path detection with md_cloned_bio() |
|  | CVE-2026-43362 | `d78840a6a38d` | claude | smb: client: fix in-place encryption corruption in SMB2_write() |
|  | CVE-2026-80636 | `35e21a4dccc5` | claude | netfilter: conntrack: revert ct extension genid infrastructure |
|  | CVE-2024-56591 | `e563d0a7cdc1` | claude | workqueue: Break up enum definitions and give names to the types |
|  | CVE-2024-56591 | `c7a40c49af92` | claude | workqueue: Cosmetic changes |
|  | CVE-2024-56591 | `d355001fa937` | claude | workqueue: Use rcu_read_lock_any_held() instead of rcu_read_lock_held() |
|  | CVE-2024-56591 | `c5140688d19a` | claude | workqueue: Rename __cancel_work_timer() to __cancel_timer_sync() |
|  | CVE-2024-56591 | `cdc6e4b329bc` | claude | workqueue: Reorganize flush and cancel[_sync] functions |
|  | CVE-2024-56591 | `c26e2f2e2fcf` | claude | workqueue: Use variable name irq_flags for saving local irq flags |
|  | CVE-2024-56591 | `c5f5b9422a49` | claude | workqueue: Introduce work_cancel_flags |
|  | CVE-2024-56591 | `e9a8e01f9b13` | claude | workqueue: Clean up enum work_bits and related constants |
|  | CVE-2024-56591 | `978b8409eab1` | claude | workqueue: Factor out work_grab_pending() from __cancel_work_sync() |
|  | CVE-2024-56591 | `afe928c1dc61` | claude | workqueue: Remove clear_work_data() |
|  | CVE-2024-56591 | `bccdc1faafaf` | claude | workqueue: Make @flags handling consistent across set_work_data() and friends |
|  | CVE-2024-56591 | `1211f3b21c2a` | claude | workqueue: Preserve OFFQ bits in cancel[_sync] paths |
|  | CVE-2024-56591 | `86898fa6b8cd` | claude | workqueue: Implement disable/enable for (delayed) work items |
|  | CVE-2024-56591 | `38f7e14519d3` | claude | workqueue: Fix UBSAN 'subtraction overflow' error in shift_and_mask() |
|  | CVE-2024-56591 | `2b0f2fc9ed62` | claude | Bluetooth: hci_conn: Use disable_delayed_work_sync |
|  | CVE-2026-23240 | `7bb09315f93d` | mainline | tls: Fix race condition in tls_sw_cancel_work_tx() |
|  | CVE-2026-64112 | `9fc75b71fdd3` | mainline | rbd: eliminate a race in lock_dwork draining on unmap |
|  | CVE-2026-68152 | `ea20c44935d6` | claude | amt: fix use-after-free in AMT delayed works |
|  | CVE-2026-74725 | `ec680ea4ba1b` | mainline | enic: fix tx_hang_reset use-after-free on device removal |
|  | CVE-2026-89797 | `75b1e88d3425` | claude | power: supply: ab8500_fg: fix use-after-free on remove |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-53185 | `4e3c87b9421d` | claude | zram: fix synchronous reads |
|  | CVE-2026-53185 | `1e9460d132cc` | claude | zram: return errors from read_from_bdev_sync |
|  | CVE-2026-74638 | `4da94744707b` | claude | drm/v3d: Serialize the scheduler timeout handlers |
|  | CVE-2026-90129 | `—` | claude | virtio_balloon: factor out virtballoon_quiesce() |
|  | CVE-2026-90129 | `7e17eef04600` | claude | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-53107 | `a57f35fc19ad` | claude | wifi: libertas: use USB anchors for tracking in-flight URBs |
|  | CVE-2026-53107 | `7c5c2b661bdb` | claude | wifi: libertas: don't kill URBs in interrupt context |
|  | CVE-2026-93090 | `687d67be3d87` | claude | firmware: arm_scmi: Clean up channels on setup failure |
|  | CVE-2026-72369 | `fb3e566cafc3` | claude | minix: avoid overflow in bitmap block count calculation |
|  | CVE-2026-53132 | `059b7dbd20a6` | claude | vsock/virtio: fix potential unbounded skb queue |
|  | CVE-2026-80581 | `17661c67b206` | claude | ASoC: SOF: ipc4-pcm: Continue the pipeline trigger in case of IPC timeout |
|  | CVE-2024-53085 | `9265fed6db60` | claude | tpm: Lock TPM chip in tpm_pm_suspend() first |
|  | CVE-2024-53085 | `17d253af4c2c` | claude | tpm: do not start chip while suspended |
|  | CVE-2026-99586 | `84c6089a365f` | claude | iommu/arm-smmu-v3: Handle ARM erratum for CONT under invalidation with SVA |
|  | CVE-2026-97985 | `94fd4debd2e3` | claude | af_unix: Update last skb marker in manage_oob(). |
|  | CVE-2026-97953 | `5e38d732ec67` | claude | net: stmmac: fix TX descriptor availability check for TSO traffic |
|  | CVE-2026-98803 | `88095728511e` | claude | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-98289 | `4a4263dfeaba` | claude | af_unix: Unify scc_index when finalising SCC in __unix_walk_scc(). |
|  | CVE-2024-26944 | `1ec17ef59168` | claude | btrfs: zoned: fix use-after-free in do_zone_finish() |
|  | CVE-2026-98126 | `88972e357507` | claude | smb/client: validate new EOF for zero range |
|  | CVE-2025-38207 | `2b12d06c37fd` | claude | mm: fix uprobe pte be overwritten when expanding vma |
|  | CVE-2026-74752 | `3dbb44d88b1e` | claude | sctp: validate cookie AUTH state before use |
|  | CVE-2026-98114 | `c61dc7b1b4a3` | claude | ksmbd: propagate DACL parsing errors |
|  | CVE-2026-98081 | `a18a6b93a284` | claude | btrfs: zoned: finish active block group cleanup if call_zone_finish() fails |
|  | CVE-2026-98125 | `01261a6fa48b` | claude | smb/client: fix stale page cache in insert/collapse range |
|  | CVE-2026-98124 | `448ba0ae65ca` | claude | smb/client: invalidate fscache for fallocate range operations |
|  | CVE-2024-47703 | `5d99e198be27` | claude | bpf, lsm: Add check for BPF LSM return value |
|  | CVE-2024-47703 | `763aa759d3b2` | claude | bpf: Fix compare error in function retval_range_within |
|  | CVE-2024-47703 | `5e0b273e0a62` | claude | bpf: Reset register bounds before narrowing retval range in check_mem_access() |
|  | CVE-2024-53176 | `3fa640d035e5` | claude | smb: During unmount, ensure all cached dir instances drop their dentry |
|  | CVE-2024-53176 | `633609c48a35` | claude | smb: client: destroy cfid_put_wq on module exit |
|  | CVE-2026-90230 | `09e8f0f93491` | claude | nvme: Add the DHCHAP maximum HD IDs |
|  | CVE-2026-90230 | `5bb96cc21883` | claude | nvmet: fix heap out-of-bounds read in nvmet_auth_negotiate() |
|  | CVE-2026-93235 | `ba8dac350faf` | claude | f2fs: fix to zero post-eof page |
|  | CVE-2026-93235 | `c2f7c32b2540` | claude | f2fs: fix to mitigate overhead of f2fs_zero_post_eof_page() |
|  | CVE-2026-93235 | `b2205d3cfd6c` | claude | f2fs: fix to off-by-one issue in f2fs_zero_post_eof_page() |
|  | CVE-2026-93235 | `5eced87b7d19` | claude | f2fs: fix to zero post-EOF data when extending file size |
|  | CVE-2026-93235 | `0b2cd5092139` | claude | f2fs: fix to zero data after EOF for compressed file correctly |
|  | CVE-2025-68768 | `1231eec6994b` | claude | inet: frags: add inet_frag_queue_flush() |
|  | CVE-2025-68768 | `006a5035b495` | claude | inet: frags: flush pending skbs in fqdir_pre_exit() |
|  | CVE-2025-68768 | `32594b098549` | claude | inet: frags: fix use-after-free caused by the fqdir_pre_exit() flush |
|  | CVE-2025-68768 | `b824476c56a1` | claude | inet: frags: invalidate queues before flushing them |
|  | CVE-2024-50211 | `b405c1e58b73` | claude | udf: refactor udf_next_aext() to handle error |
|  | CVE-2024-50211 | `c226964ec786` | claude | udf: refactor inode_bmap() to handle error |
|  | CVE-2024-50211 | `55dd5b4db3bf` | claude | udf: Make sure i_lenExtents is uptodate on inode eviction |
|  | CVE-2026-31527 | `813bbc4d33d2` | claude | hwmon: axi-fan: don't use driver_override as IRQ name |
|  | CVE-2026-31527 | `2b38efc05bf7` | claude | driver core: platform: use generic driver_override infrastructure |
|  | CVE-2026-90170 | `e9b33376bd07` | claude | ksmbd: validate ipc response length before dereferencing its fields |
|  | CVE-2024-26888 | `a6e06258f4c3` | claude | Bluetooth: msft: Fix memory leak |
|  | CVE-2026-63812 | `1f70ddb28a3c` | claude | f2fs: fix incorrect FI_NO_EXTENT handling in __destroy_extent_node() |
|  | CVE-2024-26890 | `7a6d793e9ca8` | claude | Bluetooth: hci_h5: Add ability to allocate memory for private data |
|  | CVE-2024-26890 | `de4e88ec58c4` | claude | Bluetooth: btrtl: fix out of bounds memory access |
|  | CVE-2026-99576 | `b9b036bd1e2c` | claude | f2fs: zone: fix to avoid bio split on sequential zone |
|  | CVE-2024-58241 | `989fa5171f00` | claude | Bluetooth: hci_core: Disable works on hci_unregister_dev |
|  | CVE-2026-72463 | `8045c0df98d4` | claude | xfrm: Fix dev use-after-free in xfrm async resumption |
|  | CVE-2026-45901 | `30c4d7fb59ac` | claude | netfilter: nft_quota: use atomic64_xchg for reset |
|  | CVE-2026-45901 | `7f261bb906bf` | claude | netfilter: nf_tables: revert commit_mutex usage in reset path |
|  | CVE-2026-99294 | `1d47b55b36d2` | claude | netfilter: nft_fwd_netdev: use recursion counter in neigh egress path |
|  | CVE-2026-99725 | `1f1f8e8c5176` | claude | cipso: fix optlen corruption in cipso_v4_delopt() |
|  | CVE-2026-99381 | `531aa4239b0d` | claude | smb: client: reject short or out-of-range FIND response parameters |
|  | CVE-2026-64525 | `3e5241731847` | claude | xfrm: move policy_bydst RCU sync from per-netns .exit to .pre_exit |
|  | CVE-2026-99676 | `7f8ceea0c580` | claude | refcount: provide ops for cases when object's memory can be reused |
|  | CVE-2026-99676 | `5b5d8f351dd9` | claude | net: restore refcount ordering for lockless socket access |
|  | CVE-2026-99482 | `c53791d673ed` | claude | ASoC: amd: ps: fix snd_acp63_remove() teardown ordering |
|  | CVE-2026-99571 | `2eeeaa9c1ff0` | claude | nvme-tcp: Validate the queue state under the queue lock in the address attribute |
|  | CVE-2026-99522 | `8a8088b899e4` | claude | RDMA/irdma: avoid use-after-free in icrdma_remove |
|  | CVE-2025-21907 | `b81679b1633a` | claude | mm: memory-failure: update ttu flag inside unmap_poisoned_folio |
|  | CVE-2025-39775 | `772e5b4a5e83` | claude | mm/mremap: fix WARN with uffd that has remap events disabled |
|  | CVE-2026-98295 | `d236517c264e` | claude | Bluetooth: coredump: Quiesce dump work on unregister |
|  | CVE-2024-53177 | `a9685b409a03` | claude | smb: prevent use-after-free due to open_cached_dir error paths |

### Needs a backport (202)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-143356 | `0fcb3f11a93d` | stable-queue | bpf: Move the MAC header in bpf_lwt_seg6_adjust_srh() |
| does not build | CVE-2026-143355 | `b3ad42f61832` | stable-queue | bpf: Reset skb->cb after an lwt prog pushes an IP header |
|  | CVE-2026-143354 | `d9618a619695` | stable-queue | bpf: Require BPF_LWT_REROUTE when an lwt_in prog changes the protocol |
|  | CVE-2026-143345 | `834ec9530832` | stable-queue | net: stmmac: drop split frames on AF_XDP zero-copy RX |
|  | CVE-2026-143327 | `053c50a70525` | stable-queue | regulator: qcom_spmi: don't take a sleeping lock in the SAW IPI |
|  | CVE-2026-143325 | `9e4b35c95fed` | stable-queue | gpio: mpc8xxx: Fix potential use-after-free of IRQ domain |
|  | CVE-2026-143281 | `a4387799d422` | stable-queue | nvmet-rdma: disconnect a queue on device removal |
|  | CVE-2026-143253 | `30c71476d842` | stable-queue | ipv6: Check the Home Address option again before its address is used |
|  | CVE-2026-143221 | `ff618cb00a64` | stable-queue | team: fix promisc/allmulti leak in team_port_add error path |
|  | CVE-2026-143201 | `511582022bfd` | stable-queue | net: gro: compare skb->protocol in gro_list_prepare() |
|  | CVE-2026-138864 | `7809ce47b056` | stable-queue | mm/page_counter: avoid integer overflow in effective_protection() |
|  | CVE-2026-142927 | `c94619c8a5b5` | stable-queue | ACPI: glue: Carry out companion lookup under bus_type_sem |
|  | CVE-2026-139559 | `f9cb4d296d81` | stable-queue | seg6: fix HMAC validation when an extension header precedes the SRH |
|  | CVE-2026-139275 | `fde27289503b` | stable-queue | pNFS/flexfiles: make pg_init retry loops killable |
|  | CVE-2026-142965 | `270f76c3b88c` | stable-queue | USB: serial: io_edgeport: fix potential fifo corruption |
|  | CVE-2026-143168 | `b3e3a760eb68` | stable-queue | mm/page_alloc: snapshot the preferred zone against shrink rebuilds |
|  | CVE-2026-143171 | `4cc1bcdf2e4e` | stable-queue | mm/mempolicy: read the zoneref slot once in mempolicy_slab_node() |
|  | CVE-2026-143162 | `68c183619f24` | stable-queue | net/mlx5e: SHAMPO, Disable end padding when relaxed ordering is supported |
|  | CVE-2026-143184 | `be94710b1f6b` | stable-queue | tracing/eprobe: Install the trigger for every instance that enables the eprobe |
|  | CVE-2026-143176 | `94defd41d80f` | stable-queue | errseq: don't let errseq_check_and_advance() hide later errors |
|  | CVE-2026-143002 | `824a27d391cf` | stable-queue | misc: vmw_vmci: wait for callbacks in event unsubscribe |
|  | CVE-2024-26962 | `41425f96d7aa` | mainline | dm-raid456, md/raid456: fix a deadlock for dm-raid456 while io concurrent with reshape |
|  | CVE-2024-35961 | `c6e77aa9dd82` | mainline | net/mlx5: Register devlink first under devlink lock |
|  | CVE-2024-46698 | `b49420d6a1ae` | mainline | video/aperture: optionally match the device in sysfb_disable() |
|  | CVE-2024-46678 | `2aeeef906d5a` | mainline | bonding: change ipsec_lock from spin lock to mutex |
|  | CVE-2025-38333 | `bb5eb8a5b222` | mainline | f2fs: fix to bail out in get_new_segment() |
|  | CVE-2025-38311 | `120f28a6f314` | mainline | iavf: get rid of the crit lock |
|  | CVE-2025-38372 | `2c6b640ea08b` | mainline | RDMA/mlx5: Fix unsafe xarray access in implicit ODP handling |
|  | CVE-2025-38373 | `2ed25aa7f771` | mainline | IB/mlx5: Fix potential deadlock in MR deregistration |
|  | CVE-2025-39862 | `065c79df595a` | mainline | wifi: mt76: mt7915: fix list corruption after hardware restart |
|  | CVE-2025-40146 | `b86433721f46` | mainline | blk-mq: fix potential deadlock while nr_requests grown |
|  | CVE-2025-68178 | `5d726c4dbeed` | mainline | blk-cgroup: fix possible deadlock while configuring policy |
|  | CVE-2025-71315 | `02e2681ffe1a` | mainline | drm/vkms: Convert to DRM's vblank timer |
|  | CVE-2026-99823 | `cf27412f19c9` | mainline | x86/bugs: Mitigate TSA on AMD Zen5 |
| does not build | CVE-2025-71225 | `2cc583653bbe` | mainline | md: suspend array while updating raid_disks via sysfs |
|  | CVE-2026-45973 | `ebc2164a4cd4` | mainline | RDMA/mlx5: Fix UMR hang in LAG error state unload |
|  | CVE-2026-46054 | `82544d36b172` | mainline | selinux: fix overlayfs mmap() and mprotect() access checks |
| does not build | CVE-2026-97515 | `1effa3adfe53` | mainline | i3c: master: svc: Prevent IRQ storm from false SLVSTART on NPCM845 |
|  | CVE-2026-64026 | `d2bc90cf6c75` | mainline | rxrpc: Fix DATA decrypt vs splice() by copying data to buffer in recvmsg |
|  | CVE-2026-143397 | `37dce65a0b43` | mainline | 9p: use fc->net_ns for network namespace in RDMA and socket transports |
| does not build | CVE-2026-99285 | `bb061d3de417` | mainline | netfilter: nft_byteorder: remove multi-register support |
|  | CVE-2026-53185 | `732fd9f0b9c1` | mainline | zram: fix use-after-free in zram_bvec_write_partial() |
|  | CVE-2026-74337 | `89edbdfc5d03` | mainline | bpf: Fix NMI/tracepoint re-entry deadlock on lru locks |
|  | CVE-2026-74314 | `a3a81d247651` | mainline | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-68447 | `426ffae6ecc7` | mainline | drm/amdkfd: clamp v9 CRIU control stack checkpoint copy to BO size |
| does not build | CVE-2026-93072 | `616dd89d81ad` | mainline | irqchip/renesas-irqc: Fix generic interrupt chip leak on remove |
|  | CVE-2026-139355 | `19881618ffa4` | mainline | RDMA/rxe: Hold netdev reference for transmit skbs |
|  | CVE-2026-139079 | `33154da9f780` | mainline | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-90401 | `3fe5b7c9fb72` | mainline | md: remove REQ_NOWAIT support from raid1/10/456 |
|  | CVE-2026-139759 | `a48daf145fed` | mainline | wifi: mac80211: don't send encap offload frames unencrypted |
|  | CVE-2026-139758 | `c8ddbe1e8c43` | mainline | wifi: mac80211: drop encap offload frames with a tainted key |
|  | CVE-2026-99369 | `bbfa823f624d` | mainline | NFSD: Destroy a recalled delegation the client does not hold |
|  | CVE-2026-139080 | `415ad9147484` | mainline | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-89862 | `0fb52cc63246` | mainline | scsi: qla2xxx: Fix BSG job leak on validate flash image error path |
|  | CVE-2026-138944 | `953439251b59` | mainline | media: venus: Fix iova allocation from restrict region |
| does not build | CVE-2026-90129 | `7e17eef04600` | mainline | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-143441 | `a2d1c02c59f8` | mainline | wifi: mt76: mt7915: publish wcid before MCU add commands |
| does not build | CVE-2026-90098 | `b62793a7baee` | mainline | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-139706 | `4cf50332b538` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when signing |
|  | CVE-2026-142928 | `364e520095b2` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when verifying |
|  | CVE-2026-142933 | `00f623647c33` | mainline | wifi: mac80211: don't seed an S1G sta's last_rate |
|  | CVE-2026-98085 | `387b1baefbb7` | mainline | bpf: backtrack_insn(): Handle ld_{abs,ind} subprog exit edge |
|  | CVE-2026-143242 | `8ca411c7ad2c` | mainline | btrfs: zoned: fix possible UAF in wait_eb_writebacks() |
|  | CVE-2026-143336 | `8517ed4429a2` | mainline | vdpa_sim: serialize IOTLB updates with dataplane access |
|  | CVE-2026-143335 | `acbf36deb53d` | mainline | vdpa: invalidate DMA mappings before releasing memory |
|  | CVE-2026-98420 | `d7fd1f98607f` | mainline | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-142947 | `b25af6afd2f2` | mainline | cxl/core: Skip einj_inject creation when devm_add_action_or_reset() fails |
|  | CVE-2026-100007 | `5d0e57ea8e37` | mainline | ntfs: persist the dirty state after the final put_super() commits |
|  | CVE-2026-139673 | `aee05c455ad3` | mainline | drm/amdgpu/atom: bound the VBIOS date, part number, version and build getters |
|  | CVE-2026-99973 | `ed1d71e41c7b` | mainline | PCI: qcom-ep: Deinitialize endpoint on remove |
|  | CVE-2026-138841 | `18e3e9798267` | mainline | mailbox: mtk-cmdq: Fix runtime PM leak in cmdq_mbox_flush() |
|  | CVE-2026-143330 | `c9c1c1b7b31f` | mainline | vhost-vdpa: drop the parent's vq callback before the call fd is released |
|  | CVE-2026-142926 | `96858e230843` | mainline | md/raid5: give the io_unit slab caches per-array names |
|  | CVE-2026-139636 | `48c72318ef1e` | mainline | HID: Intel-thc-hid: Intel-quicki2c: Use hid_safe_input_report() |
|  | CVE-2026-139539 | `4c90b76e0198` | mainline | md: Fix the null-ptr-deref of 'mddev->private' while submitting IO |
|  | CVE-2026-143448 | `1894ed9a664d` | mainline | RDMA/bnxt_re: Validate SRQ max_sge at create time |
|  | CVE-2026-143385 | `ff1baa01a6e1` | mainline | 9p: fall back to the normal open path for non-regular files |
| does not build | CVE-2026-138922 | `780cd10c8e78` | mainline | crypto: sa2ul - Fix HMAC key preparation |
|  | CVE-2026-143368 | `d6c18cadfc6c` | mainline | netfilter: nft_reject: prevent unbounded recursion in output hooks |
|  | CVE-2026-98996 | `6857e209015f` | mainline | fs: don't silently unmount busy mounts |
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |
|  | CVE-2026-139575 | `1c5335a69026` | mainline | RDMA/cxgb4: Do not allow userspace to write the status page |
|  | CVE-2026-139515 | `ffd583a734dc` | mainline | dmaengine: ste_dma40: Init hardware before registration |
|  | CVE-2026-139514 | `f2baf04a695d` | mainline | dmaengine: ste_dma40: Fix memcpy channel parsing |
|  | CVE-2026-139461 | `5e3bc6b44c88` | mainline | dma-direct: Restore arch_dma_alloc() for the DMA_ATTR_NO_KERNEL_MAPPING case |
|  | CVE-2026-139553 | `c31bb839fb82` | mainline | mm/memory_hotplug: fix missing rollback in __add_pages() |
|  | CVE-2026-138919 | `cf533b4d3630` | mainline | KVM: arm64: Validate the host vCPU's VM before reading it under pKVM |
|  | CVE-2026-139454 | `bcda00c78d07` | mainline | cxl/port: Attach endpoints to a dport under the lock that pins it |
|  | CVE-2026-98789 | `fbd97dd1d3ce` | mainline | bpf: Fix objects stuck in free_by_rcu_ttrace |
|  | CVE-2026-99495 | `5e9b339f3232` | mainline | s390/zcrypt: Fix and improve zcrypt reply message verification checks |
|  | CVE-2026-99493 | `7b88e8b6d714` | mainline | s390/zcrypt: Guard domain index uses against speculative bypass |
|  | CVE-2026-139453 | `f3607b6952ca` | mainline | ALSA: hda: Stop unsol events and jack polling before codec unbind |
|  | CVE-2026-143299 | `e498eb93f961` | mainline | virtio_ring: use shadow flags when detaching split descriptors |
| does not build | CVE-2026-100057 | `2d36ec73836e` | mainline | net: erspan: set lltx to avoid sch_direct_xmit deadlock |
|  | CVE-2026-142815 | `c0632d2010ff` | mainline | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142814 | `14ad1f21fbf0` | mainline | ksmbd: retry break notifications on another connection |
|  | CVE-2026-139226 | `228e21764b38` | mainline | Drivers: hv: Run VMBus kexec cleanup from syscore shutdown |
|  | CVE-2026-139452 | `7a78c18bffc6` | mainline | ALSA: hda: Disable unsol event handling at error and shutdown paths |
|  | CVE-2026-100053 | `c8b349f9daf6` | mainline | ublk: let STOP_DEV cancel the server's commands before its release |
|  | CVE-2026-143302 | `1f5bc40e33d8` | mainline | vhost-scsi: do not count PI bytes in the data length |
|  | CVE-2026-139403 | `e1d2d60b1f50` | mainline | hisi_acc_vfio_pci: fix NULL dereference in reset_prepare on PF passthrough |
|  | CVE-2026-139402 | `a80597900b8a` | mainline | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-142913 | `50f413b83b31` | mainline | ALSA: pcm: Protect delay DMA sync against concurrent HW_FREE |
|  | CVE-2026-142910 | `d5096bb9beac` | mainline | ALSA: pcm: Protect delay DMA sync in forward and rewind, too |
|  | CVE-2026-139239 | `95811c873d1b` | mainline | ibmveth: do not close twice after a failed reopen |
|  | CVE-2026-142898 | `c9b95adc755f` | mainline | ibmveth: step past bad RX correlators instead of spinning or oopsing |
|  | CVE-2026-139237 | `fd052c6823b3` | mainline | ibmveth: release the pool kobjects when probe fails |
|  | CVE-2026-139235 | `9486c89a8e15` | mainline | ibmveth: check headers in the RX large send and checksum helpers |
|  | CVE-2026-142796 | `088bfdc0d794` | mainline | mm/slab: sample slab_state once in kmem_cache_destroy() |
|  | CVE-2026-142876 | `623507b8f4fe` | mainline | drm/amdgpu/userq: wait for GPU reset before mapping or unmapping queues |
|  | CVE-2026-139087 | `fc9577079df8` | mainline | minix: reject rmdir of a directory with a corrupted link count |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | mainline | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-139323 | `ccb88db8dac8` | mainline | bpf: Don't hand out a linked element as extra element |
|  | CVE-2026-139321 | `c6dc0a288d4e` | mainline | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-139310 | `070a96b2a98f` | mainline | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-139308 | `8e83d5359644` | mainline | bpf: Fix stale offload->prog pointer after realloc |
|  | CVE-2026-139304 | `3e6d7522af2c` | mainline | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-139299 | `5bdd61e98da5` | mainline | bpf: Free what map_free() unlinks for sleepable readers |
|  | CVE-2026-139296 | `f693030a187b` | mainline | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-99975 | `10463bcd4349` | mainline | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-99874 | `90d91a192751` | mainline | drm/amdkfd: Validate the control stack of a restored queue |
|  | CVE-2026-99934 | `085bb18a0b91` | mainline | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-99792 | `2ff3730998b0` | mainline | smb/server: prevent file publication after tree disconnect |
|  | CVE-2026-143316 | `5d005ded2cb1` | mainline | Bluetooth: L2CAP: Hold incoming data until encryption key size is known |
|  | CVE-2026-142936 | `e21a6f39aa6d` | mainline | quota: initialize dquot cache before mounting rootfs |
|  | CVE-2026-143377 | `1cd28b5354ab` | mainline | bpf: Drop percpu_counter from the htab element count |
|  | CVE-2026-99932 | `7cfdfdd65579` | mainline | scsi: ufs: core: Remove completed-without-interrupt path in ufshcd_abort() |
|  | CVE-2026-139142 | `1c1f51c3ee9c` | mainline | net: bcmgenet: recover from a failed resume |
|  | CVE-2026-143315 | `674006912777` | mainline | Bluetooth: hci_sync: Copy the LE accept list under hdev->lock |
|  | CVE-2026-139188 | `c6648c9f3b51` | mainline | net: harden qdisc_pkt_len_segs_init() against malicious GSO packets |
|  | CVE-2026-143297 | `3a9892bca4dd` | mainline | blk-mq: reset queue state on scheduler teardown |
|  | CVE-2026-143318 | `19b4e5701712` | mainline | Bluetooth: hci_core: Fix queuing rx_work while workqueue is drained |
|  | CVE-2026-99860 | `6fb4e32f2ce3` | mainline | inet: frags: prevent acceptance of partially authenticated reassembly |
|  | CVE-2026-139134 | `d2bfe74a8fe2` | mainline | net: mctp: free reassembly head skb when key_add fails on SOM |
|  | CVE-2026-143259 | `0c93e25ef11a` | mainline | sched/deadline: Fix this_bw on class change of a dying task |
|  | CVE-2026-143094 | `d04ad85dd801` | mainline | spi: tegra210-quad: Unmap DMA buffers on transfer timeout |
|  | CVE-2026-143069 | `a155ef2ef795` | mainline | wifi: mac80211: fix use-after-free when MLO link setup is rolled back |
|  | CVE-2026-139139 | `0de4e69cd021` | mainline | ppp: linearize and segment bridged packets when required |
|  | CVE-2026-143291 | `f5128a767261` | mainline | can: dev: can_tdc_fill_info(): don't read automatic TDCV if interface is down |
|  | CVE-2026-143346 | `26219e9402c2` | mainline | net: stmmac: take ownership of saved RX state at poll entry |
|  | CVE-2026-143344 | `52ffd771e002` | mainline | net: stmmac: drop multi-buffer frames in XDP mode |
|  | CVE-2026-143342 | `68bdbffcae08` | mainline | net: stmmac: fix VLAN tag stripping on short and non-linear RX frames |
|  | CVE-2026-143341 | `363ff816277d` | mainline | net: stmmac: fix XDP RX buffer DMA sync length |
|  | CVE-2026-143241 | `bcad7df05237` | mainline | btrfs: zoned: don't wait for ordered extents in do_zone_finish() |
|  | CVE-2026-139165 | `a43e0718a4ab` | mainline | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-139104 | `db2c610df81e` | mainline | eth: bnxt: recycle agg buffers when Rx head buffer allocation fails |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-143070 | `9083da9dd322` | mainline | wifi: cfg80211: preserve mesh A-MSDU lengths when adding mesh headers |
|  | CVE-2026-143348 | `23fec4bd7690` | mainline | ipv6: fix fib6 walker UAF on NLM_F_REPLACE |
|  | CVE-2026-139126 | `24974185999f` | mainline | blk-mq: don't trust the cookie in blk_mq_poll() |
|  | CVE-2026-139120 | `4fcc499ea9bc` | mainline | blk-mq: set up a queue under tag_list_lock |
|  | CVE-2026-143288 | `bc2170d36586` | mainline | nvme-loop: delete the controller if a reset fails |
|  | CVE-2026-143286 | `41ad4af45ac9` | mainline | nvmet-auth: keep the old keys if the new ones fail |
|  | CVE-2026-143045 | `0df0f2480306` | mainline | smb: client: don't block dying tasks waiting for writeback on fsync |
|  | CVE-2026-143312 | `ebc4f217c1fb` | mainline | Bluetooth: SMP: Protect link keys during LTK derivation |
|  | CVE-2026-143311 | `add463a65802` | mainline | Bluetooth: SMP: Protect LTK encryption with RCU |
|  | CVE-2026-143234 | `86706ffa990e` | mainline | net: skbuff: preserve fclone lifetime when freeing stolen heads |
| does not build | CVE-2026-143020 | `4fe2c2baad01` | mainline | dm snapshot: split discards on chunk boundaries |
|  | CVE-2026-143289 | `787268686c64` | mainline | ipmr, ip6mr: queue netlink route queries out of band |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-143278 | `a0fe1a3f390a` | mainline | ipv6: Flush rt->from in rt6_uncached_list_flush_dev(). |
|  | CVE-2026-143271 | `a76ab5e733b4` | mainline | bonding: fix missing down path on speed/duplex failure after FAIL->UP |
|  | CVE-2026-143032 | `0e85145af984` | mainline | smb: client: don't write back through O_DIRECT handles |
|  | CVE-2026-143364 | `a08ba2ab79df` | mainline | bpf: Clamp the trace length before the skip test in stackid_init() |
| does not build | CVE-2026-143362 | `2962329f7c86` | mainline | bpf: Require prog fd or capability for cgroup detach |
|  | CVE-2026-143361 | `3f9780d62dd1` | mainline | bpf, cgroup: Keep the skb network offset signed |
|  | CVE-2026-143358 | `c1ca06e48e88` | mainline | bpf: Set a dst for test runs of lwt_in progs |
|  | CVE-2026-143353 | `95f1d5e4abb7` | mainline | bpf: Don't let lwt_in progs call into IPv6 when it is disabled |
|  | CVE-2026-143269 | `57889a8f6d49` | mainline | tcp: initialize send sequence numbers before deferring TFO |
|  | CVE-2026-143276 | `8e069fd3fd39` | mainline | tcp: ipv6: do not read ireq->pktopts from tcp_v6_send_synack() |
|  | CVE-2026-143160 | `d7900fa51642` | mainline | net/smc: fix lgr/lnk lifetime vs diag reader race |
|  | CVE-2026-143308 | `1eb52f35fc8f` | mainline | Bluetooth: validate retained LE Create CIS command length |
|  | CVE-2026-143307 | `ed4d302af778` | mainline | Bluetooth: validate retained LE Set CIG Parameters command length |
|  | CVE-2026-143293 | `d53c1a12ff1c` | mainline | virtio_blk: freeze the virtqueue layout at probe time |
|  | CVE-2026-143223 | `d5f898d4c472` | mainline | af_unix: Convert unsigned long to u64 for GC. |
|  | CVE-2026-143136 | `98d949a15ff9` | mainline | net: gro: invalidate frag0 after a pull |
|  | CVE-2026-143220 | `908561cc4b4d` | mainline | net/mlx5: Use only loaded devices for PTP clock operations |
|  | CVE-2026-143235 | `e5c463e5074a` | mainline | ublk: publish a new device by its id only once it is set up |
|  | CVE-2026-142988 | `2f2fe3201029` | mainline | usb: xhci: disable the correct slot on alloc_dev failure |
|  | CVE-2026-143208 | `5b310ae1eff7` | mainline | net/mlx5e: Fix ipsec core device access during profile changes |
|  | CVE-2026-143206 | `0d09de8e4f11` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec state creation |
|  | CVE-2026-143210 | `8b67debdfbf6` | mainline | net: skbuff: uncharge trimmed zerocopy frags on error |
|  | CVE-2026-143246 | `b2a161687acd` | mainline | gpiolib: fix GPIO descriptor leak in gpiod_get_array() |
|  | CVE-2026-143046 | `a2dabe73ea05` | mainline | smb: client: compare owner and group SIDs using their encoded lengths |
|  | CVE-2026-143159 | `e227b5115828` | mainline | net/smc: fix link group ownership in handshake abort |
|  | CVE-2026-139788 | `1f2c5183fc09` | mainline | cipso: stop modifying live ip_options_rcu |
|  | CVE-2026-143043 | `86aacc2f3f6b` | mainline | smb: client: fix out-of-bounds read in dfs_parse_target_referral() |
| does not build | CVE-2026-143199 | `44809e491779` | mainline | tcp: Drop any segments if DEFER_CONNECT is set. |
|  | CVE-2026-143060 | `20bed0d6ff62` | mainline | ksmbd: evaluate the DACL in order for explicit access requests |
| does not build | CVE-2026-143150 | `62754aad50d0` | mainline | tcp: fix request_sock use-after-free during Fast Open accept() |
|  | CVE-2026-143188 | `201f0531e413` | mainline | tls: Break the connection after a burst of empty data records |
|  | CVE-2026-143187 | `db6a6c6863bd` | mainline | tls: Consume empty data records in tls_sw_splice_read() |
|  | CVE-2026-143186 | `3921fb102d78` | mainline | nsh: limit recursion in nsh_gso_segment() |
|  | CVE-2026-31493 | `ef3b06742c8a` | mainline | RDMA/efa: Fix use of completion ctx after free |
|  | CVE-2026-23276 | `6f1a9140ecda` | mainline | net: add xmit recursion limit to tunnel xmit functions |
|  | CVE-2026-98329 | `e14bf37bb2b3` | mainline | wifi: mac80211: don't allow injecting frames wider than the chanctx |
|  | CVE-2026-98802 | `8ae3f4067ba4` | mainline | seg6: ensure packet data is writable before modifying SRH and IPv6 DA |
|  | CVE-2026-98800 | `0fb5751a6e41` | mainline | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
|  | CVE-2026-98853 | `006c8b834aed` | mainline | net: gso: limit recursive IP-in-IP segmentation |
|  | CVE-2024-58100 | `81f6d0530ba0` | mainline | bpf: check changes_pkt_data property for extension programs |
|  | CVE-2026-98288 | `15989abd74f1` | mainline | net: stmmac: fix TSO header length truncation |

### cve/ backport does not apply on this base (14)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-31493 | `ef3b06742c8a` | claude | RDMA/efa: Fix use of completion ctx after free |
|  | CVE-2026-23276 | `6f1a9140ecda` | claude | net: add xmit recursion limit to tunnel xmit functions |
|  | CVE-2026-23276 | `c38b8f5f791e` | claude | net: prevent NULL deref in ip[6]tunnel_xmit() |
|  | CVE-2026-23276 | `77facb35227c` | claude | net: increase IP_TUNNEL_RECURSION_LIMIT to 5 |
|  | CVE-2026-23276 | `5638504a2aa9` | claude | gtp: disable BH before calling udp_tunnel_xmit_skb() |
|  | CVE-2026-98329 | `—` | claude | wifi: cfg80211: expose nl80211_chan_width_to_mhz for wide sharing |
|  | CVE-2026-98329 | `—` | claude | wifi: cfg80211: expose cfg80211_chandef_get_width() |
|  | CVE-2026-98329 | `e14bf37bb2b3` | claude | wifi: mac80211: don't allow injecting frames wider than the chanctx |
| does not build | CVE-2026-98802 | `8ae3f4067ba4` | claude | seg6: ensure packet data is writable before modifying SRH and IPv6 DA |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
| does not build | CVE-2026-98853 | `006c8b834aed` | claude | net: gso: limit recursive IP-in-IP segmentation |
|  | CVE-2024-58100 | `81f6d0530ba0` | claude | bpf: check changes_pkt_data property for extension programs |
|  | CVE-2024-58100 | `ac6542ad9275` | claude | bpf: fix null dereference when computing changes_pkt_data of prog w/o subprogs |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |

### Not affected per work package (needs review) (1)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2024-35843 | `def054b01a86` | mainline | iommu/vt-d: Use device rbtree in iopf reporting path |

### Not affected (reviewed) (157)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2024-26672 | `4f32504a2f85` | mainline | drm/amdgpu: Fix variable 'mca_funcs' dereferenced before NULL check in 'amdgpu_mca_smu_get_mca_entry()' — amdgpu_mca_smu_get_mca_entry() (7ff607e27233) not in 6.1 |
| does not build | CVE-2024-35931 | `601429cca96b` | mainline | drm/amdgpu: Skip do PCI error slot reset during RAS recovery — fix is for GC 9.4.3, which 6.1 does not support |
|  | CVE-2024-26691 | `10c02aad111d` | mainline | KVM: arm64: Fix circular locking dependency — 6.1 pkvm.c has no pkvm_create_hyp_vm() |
|  | CVE-2024-26914 | `39079fe8e660` | mainline | drm/amd/display: fix incorrect mpc_combine array size — no pipe_slice_table.mpc_combines (9d1e17227888) in 6.1 |
|  | CVE-2024-26913 | `faf51b201bc4` | mainline | drm/amd/display: Fix dcn35 8k30 Underflow/Corruption Issue — no dc/dml2 and no DCN 3.5 in 6.1 |
|  | CVE-2024-36024 | `6226a5aa7737` | mainline | drm/amd/display: Disable idle reallow as part of command/gpint execution — no DCN35 IPS idle-reallow code in 6.1 |
|  | CVE-2024-26758 | `1baae052cccd` | mainline | md: Don't ignore suspended array in md_check_recovery() — needs f52f5c71f3d4; 6.1 __md_stop_writes() reaps the sync thread directly |
|  | CVE-2024-26757 | `55a48ad2db64` | mainline | md: Don't ignore read-only array in md_check_recovery() — needs f52f5c71f3d4; 6.1 reaps the sync thread directly |
|  | CVE-2024-26756 | `ad39c08186f8` | mainline | md: Don't register sync_thread for reshape directly — needs f52f5c71f3d4 (v6.7) |
|  | CVE-2024-26836 | `6f7d0f5fd8e4` | mainline | platform/x86: think-lmi: Fix password opcode ordering for workstations — current_value_store() opcode branch (4ca9c3d404ce) not in 6.1 |
|  | CVE-2024-27411 | `f6ecfdad359a` | mainline | drm/nouveau: keep DMA buffers required for suspend/resume — nvkm gsp r535.c not in 6.1 |
|  | CVE-2024-35794 | `16c4770c75b1` | mainline | dm-raid: really frozen sync_thread during suspend — regression from f52f5c71f3d4, not in 6.1 |
|  | CVE-2024-36951 | `0cac183b98d8` | mainline | drm/amdkfd: range check cp bad op exception interrupts — no KFD debugger in 6.1 |
|  | CVE-2024-35957 | `89436f4f5412` | mainline | iommu/vt-d: Fix WARN_ON in iommu probe path — device rbtree (1a75cc710b95) not in 6.1 |
|  | CVE-2024-40969 | `3bdb7f161697` | mainline | f2fs: don't set RO when shutting down f2fs — no f2fs_handle_critical_error(); shutdown never sets read-only |
|  | CVE-2024-36002 | `38d7b94e81d0` | mainline | dpll: fix dpll_pin_on_pin_register() for multiple parent pins — no drivers/dpll in 6.1 |
|  | CVE-2024-42118 | `3ac31c9a707d` | mainline | drm/amd/display: Do not return negative stream id for array — resource_stream_to_stream_idx() not in 6.1 |
|  | CVE-2024-36887 | `387f295cb215` | mainline | e1000e: change usleep_range to udelay in PHY mdic access — 6dbdd4de0362 absent; MDIC routines use udelay() |
|  | CVE-2024-46729 | `3941a3aa4b65` | mainline | drm/amd/display: Fix incorrect size calculation for loop — no DCN 3.5 (dcn35_dccg.c) in 6.1 |
|  | CVE-2024-46727 | `871cd9d881fa` | mainline | drm/amd/display: Add otg_master NULL check within resource_log_pipe_topology_update — resource_log_pipe_topology_update() not in 6.1 |
|  | CVE-2024-46806 | `1a00f2ac82d6` | mainline | drm/amdgpu: Fix the warning division or modulo by zero — aqua_vanjaram.c (MI300) not in 6.1 |
|  | CVE-2024-47662 | `466423c6dd8a` | mainline | drm/amd/display: Remove register from DCN35 DMCUB diagnostic collection — dmub_dcn35.c not in 6.1 |
|  | CVE-2024-46870 | `7c70e60fbf4b` | mainline | drm/amd/display: Disable DMCUB timeout for DCN35 — no DCN 3.5 (dcn35_resource.c) in 6.1 |
|  | CVE-2024-43901 | `5af757124792` | mainline | drm/amd/display: Fix NULL pointer dereference for DTN log in DCN401 — no dpp_get_gamut_remap and no DCN401 in 6.1 |
|  | CVE-2024-46776 | `3a82f62b0d9d` | mainline | drm/amd/display: Run DC_LOG_DC after checking link->link_enc — construct_phy() logs only after the link_enc NULL check |
|  | CVE-2024-46760 | `adc539784c98` | mainline | wifi: rtw88: usb: schedule rx work after everything is set up — no rtw88 usb.c in 6.1 |
|  | CVE-2024-41052 | `5a88a3f67e37` | mainline | vfio/pci: Init the count variable in collecting hot-reset devices — 6.1 counts into zeroed fill.max; f6944d4a0b87 absent |
|  | CVE-2024-49916 | `4b6377f0e960` | mainline | drm/amd/display: Add NULL check for clk_mgr and clk_mgr->funcs in dcn401_init_hw — DCN401 (dcn401_hwseq.c) not in 6.1 |
|  | CVE-2024-49893 | `58a8ee96f84d` | mainline | drm/amd/display: Check stream_status before it is used — commit_planes_for_stream_fast() not in 6.1 |
|  | CVE-2024-49910 | `dd340acd42c2` | mainline | drm/amd/display: Add NULL check for function pointer in dcn401_set_output_transfer_func — DCN 4.0.1 and dc/hwss not in 6.1 |
|  | CVE-2024-44933 | `da03f5d1b2c3` | mainline | bnxt_en : Fix memory out-of-bounds in bnxt_fill_hw_rss_tbl() — 98ba1d931f61 absent; RSS table set unconditionally |
|  | CVE-2024-49908 | `0fe20258b498` | mainline | drm/amd/display: Add null check for 'afb' in amdgpu_dm_update_cursor (v2) — fixed in 6.1.113 by stable bd0e24e5e608 |
|  | CVE-2024-50057 | `db63d9868f7f` | mainline | usb: typec: tipd: Free IRQ only if it was requested before — 6.1 tipd has no polling mode |
|  | CVE-2024-46712 | `e9fd436bb8fb` | mainline | drm/vmwgfx: Disable coherent dumb buffers without 3d — vmw_dumb_create() surface path (d6667f0ddf46) not in 6.1 |
|  | CVE-2024-49988 | `ee426bfb9d09` | mainline | ksmbd: add refcnt to ksmbd_conn struct — stable 76b01d15e7d2 gives opinfo a counted conn ref |
|  | CVE-2024-50097 | `6be063071a45` | mainline | net: fec: don't save PTP state if PTP is unsupported — no fec_ptp_save_state() in 6.1 |
| does not build | CVE-2024-50217 | `aec8e6bf8391` | mainline | btrfs: fix use-after-free of block device file in __btrfs_free_extra_devids() — no bdev_file in 6.1; close sets device->bdev = NULL |
|  | CVE-2024-56775 | `27227a234c14` | mainline | drm/amd/display: Fix handling of plane refcount — restore_planes_and_stream_state() not in 6.1 dc.c |
|  | CVE-2024-57872 | `897df60c16d5` | mainline | scsi: ufs: pltfrm: Dellocate HBA during ufshcd_pltfrm_remove() — stable d06eb2620d3b frees the host via devres |
|  | CVE-2024-58053 | `0e56ebde245e` | mainline | rxrpc: Fix handling of received connection abort — 6.1 completion wakes calls; no poke model |
|  | CVE-2024-54191 | `7a17308c1788` | mainline | Bluetooth: iso: Fix circular lock in iso_conn_big_sync — no iso_conn_big_sync() or PA/BIG sync path in 6.1 |
|  | CVE-2024-57935 | `0572eccf239c` | mainline | RDMA/hns: Fix accessing invalid dip_ctx during destroying QP — hr_qp->dip (faa62440a577) not in 6.1 |
|  | CVE-2025-21634 | `3cb97a927fff` | mainline | cgroup/cpuset: remove kernfs active break — stable 2d6a67c2b3b8 removes the WARN; upstream change needs sync hotplug |
|  | CVE-2025-21679 | `fe4de594f7a2` | mainline | btrfs: add the missing error handling inside get_canonical_dev_path — get_canonical_dev_path() (7e06de7c83a7) not in 6.1 |
|  | CVE-2025-21985 | `8adbb2a98b00` | mainline | drm/amd/display: Fix out-of-bound accesses — no dc/dml2 in 6.1 |
|  | CVE-2025-38038 | `db1cafc77aaa` | mainline | cpufreq: amd-pstate: Remove unnecessary driver_lock in set_boost — 6.1 set_boost takes no amd_pstate_driver_lock |
|  | CVE-2025-21836 | `8802766324e1` | mainline | io_uring/kbuf: reallocate buf lists on upgrade — judgment: every buffer-list reader holds uring_lock; no mmap/RCU readers |
|  | CVE-2025-38080 | `3a7810c212bc` | mainline | drm/amd/display: Increase block_sequence array size — no block_sequence / hwss_build_fast_sequence in 6.1 |
|  | CVE-2025-21942 | `5a4041f2c472` | mainline | btrfs: zoned: fix extent range end unlock in cow_file_range() — 6.1 cow_file_range() -EAGAIN path unlocks the range |
|  | CVE-2025-21923 | `e53fc232a65f` | mainline | HID: hid-steam: Fix use-after-free when detaching device — 6.1 steam_remove() destroys client_hdev before cancelling work |
| does not build | CVE-2025-22028 | `36cef585e2a3` | mainline | media: vimc: skip .s_stream() for stopped entities — no call_s_stream() WARN; vimc stop handles a never-started subdev |
|  | CVE-2025-22006 | `5f079290e591` | mainline | net: ethernet: ti: am65-cpsw: Fix NAPI registration sequence — 6.1 adds NAPI before requesting IRQs; 681eb2beb3ef absent |
|  | CVE-2025-22043 | `542027e123fc` | mainline | ksmbd: add bounds check for durable handle context — no ksmbd durable handles in 6.1 |
| does not build | CVE-2025-38099 | `14d17c78a4b1` | mainline | Bluetooth: Disable SCO support if READ_VOICE_SETTING is unsupported/broken — READ_VOICE_SETTING quirk (ff26b2dd6568) not in 6.1 |
|  | CVE-2025-37878 | `0ba3a4ab76fd` | mainline | perf/core: Fix WARN_ON(!ctx) in __free_event() for partial init — no pmu_ctx in 6.1 |
|  | CVE-2025-37802 | `1df0d4c61613` | mainline | ksmbd: fix WARNING "do not call blocking ops when !TASK_RUNNING" — ksmbd durable scavenger (d484d621d40f) not in 6.1 |
|  | CVE-2025-38017 | `d9ec73301099` | mainline | fs/eventpoll: fix endless busy loop after timeout has expired — 0a65bc27bd64 missing; no ep_schedule_timeout() |
|  | CVE-2025-38140 | `121218bef4c1` | mainline | dm: limit swapping tables for devices with zone write plugs — no zone write plugs in 6.1 |
|  | CVE-2025-37965 | `9984db637420` | mainline | drm/amd/display: Fix invalid context error in dml helper — no dc/dml2 in 6.1 |
|  | CVE-2025-38014 | `a409e919ca32` | mainline | dmaengine: idxd: Refactor remove call with idxd_cleanup() helper — upstream reverted the put_device(); applying it adds a double put |
|  | CVE-2025-38369 | `17502e7d7b71` | mainline | dmaengine: idxd: Check availability of workqueue allocated by idxd wq driver before using — idxd event log drain not in 6.1 |
|  | CVE-2025-38092 | `10379171f346` | mainline | ksmbd: use list_first_entry_or_null for opinfo_get_list() — list_first_or_null_rcu() already returns NULL on empty list |
|  | CVE-2025-38675 | `94d077c33173` | mainline | xfrm: state: initialize state_ptrs earlier in xfrm_state_find — 6.1 already calls xfrm_hash_ptrs_get() right after rcu_read_lock() (stable 80610185e9dd); no state cache path |
|  | CVE-2025-38438 | `6c038b58a2dc` | mainline | ASoC: SOF: Intel: hda: Use devm_kstrdup() to avoid memleak. — remove_file_ext() absent; fixup_tplg_name() frees its buffer |
|  | CVE-2025-39762 | `158b9201c17f` | mainline | drm/amd/display: add null check — dc_get_host_router_index() not in 6.1 |
|  | CVE-2025-38379 | `3bbe46716092` | mainline | smb: client: fix warning when reconnecting channel — 42ca547b13a2 absent; smb2_reconnect() never queues query_interfaces |
|  | CVE-2025-38411 | `9df7b5ebead6` | mainline | netfs: Fix double put of request — no netfs misc.c or netfs_collect_in_app() in 6.1 |
| does not build | CVE-2025-38656 | `cf80c02a9fdb` | mainline | wifi: iwlwifi: Fix error code in iwl_op_mode_dvm_start() — start() returns NULL on error; caller treats it as failure |
|  | CVE-2025-39747 | `1c8c354098ea` | mainline | drm/msm: Add error handling for krealloc in metadata setup — The vulnerable function msm_ioctl_gem_info_set_metadata() does not exist in 6.1. |
|  | CVE-2025-39707 | `b4a69f7f29c8` | mainline | drm/amdgpu: check if hubbub is NULL in debugfs/amdgpu_dm_capabilities — The vulnerable function `capabilities_show()` (debugfs file `amdgpu_dm_capabilities`) does not exist in 6.1. |
|  | CVE-2025-39779 | `b1511360c8ac` | mainline | btrfs: subpage: keep TOWRITE tag until folio is cleaned — The bug needs a folio that is still dirty when `btrfs_subpage_set_writeback()` starts writeback. |
|  | CVE-2025-40339 | `859958a7faef` | mainline | drm/amdgpu: fix nullptr err of vm_handle_moved — Upstream adds a `prt_va` update before `amdgpu_vm_handle_moved()` in `amdgpu_amdkfd_gpuvm_restore_process_bos( |
|  | CVE-2025-39882 | `4de37a48b6b5` | mainline | drm/mediatek: fix potential OF node use-after-free — The vulnerable code is absent in 6.1. |
|  | CVE-2025-40247 | `830d68f2cb8a` | mainline | drm/msm: Fix pgtable prealloc error path — The fix changes `msm_iommu_pagetable_prealloc_allocate()` and `msm_iommu_pagetable_prealloc_cleanup()` in `dri |
|  | CVE-2025-40348 | `6ed8bfd24ce1` | mainline | slab: Avoid race on slab->obj_exts in alloc_slab_obj_exts — The vulnerable code (`alloc_slab_obj_exts()`, `mark_failed_objexts_alloc()`, `OBJEXTS_ALLOC_FAIL`) does not ex |
|  | CVE-2025-40354 | `bec947cbe9a6` | mainline | drm/amd/display: increase max link count and fix link->enc NULL pointer access — 6.1 has neither part of the vulnerable code. |
|  | CVE-2025-40266 | `103e17aac09c` | mainline | KVM: arm64: Check the untrusted offset in FF-A memory share — The vulnerable code is absent in 6.1. arch/arm64/kvm/hyp/nvhe/ffa.c does not exist. |
|  | CVE-2025-71202 | `e37d5a2d60a3` | mainline | iommu/sva: invalidate stale IOTLB entries for kernel address space — The stale IOTLB entries come from SVA on x86. The x86 IOMMU walks the CPU page tables, including the kernel ha |
|  | CVE-2025-68300 | `7b6dcd9bfd86` | mainline | fs/namespace: fix reference leak in grab_requested_mnt_ns — The vulnerable function does not exist in 6.1. |
|  | CVE-2025-68357 | `7fd8720dff2d` | mainline | iomap: allocate s_dio_done_wq for async reads as well — The bug source, mainline 222f2c7c6d14 ("iomap: always run error completions in |
|  | CVE-2025-68226 | `abd29b6e17a9` | mainline | smb: client: fix incomplete backport in cfids_invalidation_worker() — Fixed in the patch set: patch 0064 (3fa640d035e5, CVE-2024-53176) calls close_cached_dir(). |
|  | CVE-2025-68299 | `d27c71257825` | mainline | afs: Fix delayed allocation of a cell's anonymous key — The bug is a use of `cell->anonymous_key` before the cell is activated. |
|  | CVE-2026-22983 | `7d11e047eda5` | mainline | net: do not write to msg_get_inq in callee — The bug is a NULL pointer dereference in `unix_stream_read_generic()` (`net/unix/af_unix.c`). |
|  | CVE-2026-22995 | `f0d385f6689f` | mainline | ublk: fix use-after-free in ublk_partition_scan_work — The bug is in `ublk_partition_scan_work()`. Commit 7fc4da6a304b ("ublk: scan partition in async way") added th |
|  | CVE-2026-23117 | `42fb5f3deb58` | mainline | ice: add missing ice_deinit_hw() in devlink reinit path — The fix adds `ice_deinit_hw()` to `ice_devlink_reinit_down()`. 6.1 has no devlink reinit path. |
| does not build | CVE-2026-23088 | `90f9f5d64cae` | mainline | tracing: Fix crash on synthetic stacktrace field usage — 6.1 lacks 288709c9f3b0, so no hist variable holds a stacktrace; check_synth_field() rejects the reproducer |
|  | CVE-2026-43220 | `9e249c484128` | mainline | iommu/amd: serialize sequence allocation under concurrent TLB invalidations — The bug: `cmd_sem_val` is incremented outside `iommu->lock`, so CMD_COMPL_WAIT commands can be queued out of s |
|  | CVE-2026-23200 | `bbf4a17ad9ff` | mainline | ipv6: Fix ECMP sibling count mismatch when clearing RTF_ADDRCONF — The bug comes from f72514b3c569 ("ipv6: clear RA flags when adding a static route"). |
|  | CVE-2026-31536 | `9da82dc73cb0` | mainline | smb: server: let send_done handle a completion without IB_SEND_SIGNALED — Upstream fixes `send_done()` for an unsignaled sibling send that completes with an error. In mainline, the smb |
|  | CVE-2026-46245 | `226a40c06a18` | mainline | drm/amd/display: Fix dc_link NULL handling in HPD init — The flagged code is absent in 6.1. The bug is a dc_link NULL check |
|  | CVE-2026-43318 | `b18fc0ab8373` | mainline | drm/amdgpu: fix sync handling in amdgpu_dma_buf_move_notify — The bug: `amdgpu_dma_buf_move_notify()` passes its `ticket` to `amdgpu_vm_handle_moved()`. |
|  | CVE-2026-23341 | `8363c0286333` | mainline | accel/amdxdna: Fix crash when destroying a suspended hardware context — The amdxdna driver does not exist in Linux 6.1. |
|  | CVE-2026-23288 | `1110a949675e` | mainline | accel/amdxdna: Fix out-of-bounds memset in command slot handling — The driver does not exist in 6.1. |
|  | CVE-2026-23348 | `96a1fd0d84b1` | mainline | cxl: Fix race of nvdimm_bus object when creating nvdimm objects — The race needs code from `f17b558d6663` ("cxl/pmem: Refactor nvdimm device registration, delete the workqueue" |
|  | CVE-2026-43369 | `062ea905fff7` | mainline | drm/amd: Fix NULL pointer dereference in device cleanup — The vulnerable call path is absent in 6.1. |
|  | CVE-2026-43367 | `72ecb1dae727` | mainline | drm/amd: Fix a few more NULL pointer dereference in device cleanup — The NULL version pointer cannot occur in 6.1. No commit made. |
|  | CVE-2026-31437 | `e9075e420a1e` | mainline | netfs: Fix NULL pointer dereference in netfs_unbuffered_write() on retry — The bug is in netfs_unbuffered_write() in fs/netfs/direct_write.c. It comes from |
|  | CVE-2026-43070 | `a3125bc01884` | mainline | bpf: Reset register ID for BPF_END value tracking — The bug is in scalar_byte_swap(). That function comes from 9d2119984224 ("bpf: Add bitwise tracking for BPF_EN |
|  | CVE-2026-43440 | `87c2302813ab` | mainline | net/mana: Null service_wq on setup error to prevent double destroy — The workqueue does not exist in 6.1. No commit made. |
|  | CVE-2026-31516 | `29fe3a61bcdc` | mainline | xfrm: prevent policy_hthresh.work from racing with netns teardown — 6.1 stable commit 5850bc4e1d0a ("xfrm: prevent policy_hthresh.work from racing with netns teardown") already f |
|  | CVE-2026-31729 | `d2d8c17ac01a` | mainline | usb: typec: ucsi: validate connector number in ucsi_notify_common() — A 6.1 stable commit already fixes the out-of-bounds access. No commit made. |
|  | CVE-2026-31513 | `9d87cb22195b` | mainline | Bluetooth: L2CAP: Fix stack-out-of-bounds read in l2cap_ecred_conn_req — The bug comes from c28d2bff7044 ("Bluetooth: L2CAP: Fix result of L2CAP_ECRED_CONN_RSP |
|  | CVE-2026-31413 | `c845894ebd6f` | mainline | bpf: Fix unsound scalar forking in maybe_fork_scalars() for BPF_OR — 6.1 has no `maybe_fork_scalars()` in `kernel/bpf/verifier.c`. |
|  | CVE-2026-43115 | `a6fc88b22bc8` | mainline | srcu: Use irq_work to start GP in tiny SRCU — 6.12.y reverted this backport (aaf9de6160d6): it breaks UP builds without IRQ_WORK. No call_srcu() under pi_lock in 6.1; Armbian 6.1 kernels are SMP. |
|  | CVE-2026-31458 | `1bfe9fb5ed26` | mainline | mm/damon/sysfs: check contexts->nr before accessing contexts_arr[0] — 6.1.y stable commit dee11efae9e7 (v6.1.168) already has this fix. |
|  | CVE-2026-31742 | `40014493cece` | mainline | vt: discard stale unicode buffer on alt screen exit after resize — The bug is in leave_alt_screen(). It restores vc_saved_uni_lines. Commit 5eb608319bb5 ("vt: save/restore unico |
|  | CVE-2026-43323 | `1319ea57529e` | mainline | sched/fair: Fix zero_vruntime tracking fix — The fix changes `cfs_rq::zero_vruntime` tracking in the EEVDF scheduler. 6.1 does not have EEVDF. |
|  | CVE-2026-46017 | `3bac01168982` | mainline | mm: fix deferred split queue races during migration — The bug comes from 8a8ca142a488 ("mm: migrate: requeue destination folio on deferred split |
|  | CVE-2026-31648 | `f58df566524e` | mainline | mm: filemap: fix nr_pages calculation overflow in filemap_map_pages() — 6.1 filemap_map_pages() maps one page per loop with do_set_pte(); no nr_pages or filemap_map_folio_range() |
|  | CVE-2026-43084 | `936206e3f6ff` | mainline | netfilter: nfnetlink_queue: make hash table per queue — The bug is in the global verdict rhashtable nfqnl_packet_map. It comes from e19079adcd26 ("netfilter: nfnetlin |
|  | CVE-2026-45988 | `0422e7a4883f` | mainline | rxrpc: Fix re-decryption of RESPONSE packets — The bug: a RESPONSE packet is decrypted in place in the sk_buff. On a temporary error |
|  | CVE-2026-46147 | `73b9c1e5da84` | mainline | KVM: arm64: Fix pin leak and publication ordering in __pkvm_init_vcpu() — 6.1 has no `__pkvm_init_vcpu()` or `pkvm_load_hyp_vcpu()`. |
|  | CVE-2026-53285 | `183182235f6d` | mainline | drm/amd/display: Wrap DCN32 phantom-plane allocation in DC_RUN_WITH_PREEMPTION_ENABLED — In 6.1, the phantom-plane allocation never enters vmalloc, so the BUG_ON() cannot trigger. |
|  | CVE-2026-64060 | `5046a34f0643` | mainline | netfs: Fix leak of request in netfs_write_begin() error handling — The leaked reference does not exist in 6.1. |
|  | CVE-2026-46274 | `d6a2d7b04b5a` | mainline | io-wq: check that the predecessor is hashed in io_wq_remove_pending() — A 6.1 stable commit already fixes the bug. No commit made. |
|  | CVE-2026-52966 | `dc366607c41c` | mainline | drm: Replace old pointer to new idr — The vulnerable function `drm_gem_change_handle_ioctl()` does not exist in 6.1. |
|  | CVE-2026-64212 | `d733ed481fd2` | mainline | wifi: iwlwifi: mld: don't dereference a pointer before NULL checking it — The bug is in iwl_mld_remove_link() in drivers/net/wireless/intel/iwlwifi/mld/link.c. |
|  | CVE-2026-98880 | `24f7d1824b75` | mainline | ntfs3: handle set_blocksize failures — The bug needs a block size larger than PAGE_SIZE. |
|  | CVE-2026-72042 | `6aa9e61c4646` | mainline | ipmi: Fix user refcount underflow in event delivery — 6.1 backport f63723ca7d76 of b52da4054ee0 has no extra kref_put in the handle_read_event_rsp() rollback; stale put came with 3be997d5a64a, not in 6.1 |
|  | CVE-2026-64016 | `3515503322f4` | mainline | ksmbd: fix durable reconnect error path file lifetime — The vulnerable durable reconnect path does not exist in 6.1. |
|  | CVE-2026-63999 | `266297692f97` | mainline | ethtool: rss: fix indir_table and hkey leak on get_rxfh failure — net/ethtool/rss.c from 7112a04664bf (v6.2) not in 6.1 |
|  | CVE-2026-63983 | `9552b11e3eda` | mainline | net/sched: fix packet loop on netem when duplicate is on — 6.1 has stable commit 325f5ec67cc0 ("net/sched: Restrict conditions for adding duplicating netems to qdisc tree", backport of ec8e0e3d7ade). |
|  | CVE-2026-63885 | `7164d78559b0` | mainline | drm/gem: fix race between change_handle and handle_delete — The vulnerable function does not exist in this tree. |
|  | CVE-2026-53243 | `6d99479799c6` | mainline | rseq: Fix using an uninitialized stack variable in rseq_exit_user_update() — The vulnerable code does not exist in 6.1. |
|  | CVE-2026-53143 | `352ea59028ea` | mainline | drm/amdkfd: Fix buffer overflow in SDMA queue checkpoint/restore on GFX11 — 6.1 `drivers/gpu/drm/amd/amdkfd/kfd_mqd_manager_v11.c` has no `checkpoint_mqd`/`restore_mqd` callbacks. |
|  | CVE-2026-68205 | `06cb687a5132` | mainline | media: v4l2-fwnode: Fix subdev owner overwritten in v4l2_async_register_subdev_sensor() — 6.1 never sets sd->owner; prerequisite 8a718752f5c3 is absent. |
|  | CVE-2026-53156 | `5b6b6fc49189` | mainline | nvmem: core: fix use-after-free bugs in error paths — The use-after-free needs NVMEM layout code that 6.1 does not have. |
|  | CVE-2026-53145 | `1a4f03d22fb6` | mainline | drm/gem: Try to fix change_handle ioctl, attempt 4 — The vulnerable function `drm_gem_change_handle_ioctl()` and the `DRM_IOCTL_GEM_CHANGE_HANDLE` ioctl do not exist in 6.1. |
|  | CVE-2026-74342 | `6cccc49b027c` | mainline | kernfs: link kn to its parent before the LSM init hook — Bug commit 1e7cd8a53b72 (simple_xattr per-sb cache) is not in 6.1. |
|  | CVE-2026-63816 | `e0288584baa5` | mainline | f2fs: atomic: fix UAF issue on f2fs_inode_info.atomic_inode — 6.1 f2fs has no atomic_inode field or COW-file GC path. |
|  | CVE-2026-74432 | `4bdb9e471f5b` | mainline | rxrpc: Fix leak of released call in recvmsg(MSG_PEEK) — 6.1 backport cb720b068b18 of 962fb1f651c2 has no MSG_PEEK condition; recvmsg always puts the call |
|  | CVE-2026-72395 | `9ef7dacd4421` | mainline | hwmon: (pmbus) Fix passing events to regulator core — 6.1 backport f0c9ea9c3a20 of 754bd2b4a084 adds only update_lock; no regulator event worker in 6.1 pmbus |
|  | CVE-2026-72376 | `c9c3b615a462` | mainline | afs: Fix misplaced inc of net->cells_outstanding — the vulnerable code is absent in 6.1. |
|  | CVE-2026-72373 | `794a01110390` | mainline | afs: Fix missing NULL pointer check in afs_break_some_callbacks() — 6.1 afs_break_some_callbacks() already checks if (volume). |
|  | CVE-2026-68112 | `00f4050f7c36` | mainline | drm/amdgpu/gfx9.4.3: replace BUG_ON() with WARN_ON() — The vulnerable file does not exist in 6.1. |
|  | CVE-2026-68412 | `c6659f66d4ee` | mainline | wifi: cfg80211: Fix an error handling path in cfg80211_wext_siwscan() — 6.1 already frees creq when the SSID length check fails. |
|  | CVE-2026-68337 | `3f4920d165b2` | mainline | bpf: Reject redirect helpers without a bpf_net_context — 6.1 uses per-CPU bpf_redirect_info; it has no bpf_net_context. |
|  | CVE-2026-74506 | `4af1ec68d54b` | mainline | afs: Fix UAF when sending a message — The UAF needs an async op call where `afs_make_call()` runs without a caller ref. |
|  | CVE-2026-74531 | `5761d003daa9` | mainline | Bluetooth: hci_conn: hold conn reference in abort_conn_sync() — 6.1 has no hci_conn.c abort_conn_sync(); mgmt.c version passes the handle, not a conn pointer |
|  | CVE-2026-80704 | `114b42507b6a` | mainline | drm/amd/display: use proper context for logging — In 6.1 the DC log macros do not read DC_LOGGER, so no context is dereferenced. |
|  | CVE-2026-80820 | `527eaaefddb6` | mainline | xfs: don't livelock in scrub on a circular unlinked list — The vulnerable loops do not exist in 6.1. |
|  | CVE-2026-74639 | `2615f0fb90df` | mainline | ALSA: us144mkii: re-anchor capture URBs on resubmission — 6.1 has no us144mkii driver. |
|  | CVE-2026-74642 | `f8a80cfb6861` | mainline | ALSA: usb: Fix UAF at delayed release of MIDI2 EPs — sound/usb/midi2.c and include/sound/ump.h do not exist in 6.1. |
|  | CVE-2026-93238 | `bf09b9d7cd78` | mainline | s390/vfio-ap: fix potential use of uninitialized apm_filtered bitmap — drivers/s390/crypto/vfio_ap_ops.c: vfio_ap_mdev_hot_plug_cfg() in 6.1 has no apm_filtered bitmap. |
|  | CVE-2026-98162 | `39f203209671` | mainline | smb/server: fix tree connection leak in smb2_tree_connect() — 6.1.193 has stable 63f5939b5047; upstream's TREE_DISCONNECTED set would make the disconnect return -ENOENT |
|  | CVE-2026-98365 | `d10e2a08799e` | mainline | RDMA/rxe: Fix integer overflow in mr_check_range() leading to OOB access — 6.1 mr_check_range() already uses an overflow-safe check. |
|  | CVE-2026-98044 | `e7d28823c662` | mainline | bpf: Reject legacy packet loads from callbacks — needs the 6.4 backtracking rework; 6.1 returns -ENOTSUPP and marks all scalars precise, no -EFAULT |
|  | CVE-2026-98508 | `846b3c64fe3e` | mainline | drm/virtio: fix NULL pointer dereference on fence allocation failure — fix already in patch set 0110 (6.1.y 1/2 adds the !out_fence check) |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment — 6.1 has no arm64 BRBE driver; x86 never writes new_type or priv. |
|  | CVE-2026-98820 | `ab6c756f28c7` | mainline | blk-mq: set RQF_USE_SCHED when the operation is known — 6.1 has no RQF_USE_SCHED (dd6216bb16e8); cached-request paths check op_is_flush(). |
|  | CVE-2026-98939 | `e3ee38c1bc0b` | mainline | x86/mm: Drop unnecessary PMD page copy when freeing — Fixes d5d8b8662e6e is absent; set_memory.c takes no init_mm mmap lock. |
|  | CVE-2026-98719 | `8abbc76120a7` | mainline | KVM: SEV: Nullify "have run CPUs" mask pointer when freeing it — have_run_cpus does not exist in 6.1; SEV uses wbinvd_on_all_cpus(). |
|  | CVE-2026-98839 | `39495ef5d6f8` | mainline | vt: selection: Fix unsigned underflow and slab-out-of-bounds read in paste_selection() — The loop recomputes count under the lock; 80fa7a033785 is not in 6.1. |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — 6.1 has no active namespace references (no nscommon.c, ns_ref_active); put_nsproxy() is a plain count |
|  | CVE-2026-99093 | `2fb552b0bee7` | mainline | mm: don't schedule deferred kernel page table freeing while booting — pagetable_free_kernel() and deferred kernel page-table freeing do not exist in 6.1. |
|  | CVE-2026-99570 | `e74476ad8162` | mainline | f2fs: fix to invalidate curseg if change_curseg() fails — change_curseg() returns void in 6.1; error paths (245930617c9b) not in 6.1 |
|  | CVE-2026-99151 | `55a67aa89342` | mainline | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions — 8fa813b7fd1e brings the bug; 6.1 lacks it and the USB4 bandwidth code. |

### Not affected per CVE record (stable queued the fix) (4)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
| does not build | CVE-2026-23461 | `752a6c9596dd` | stable-queue | Bluetooth: L2CAP: Fix use-after-free in l2cap_unregister_user |
| does not build | CVE-2026-139381 | `115e6a21c88a` | stable-queue | Bluetooth: L2CAP: hold l2cap_conn::lock in l2cap_connect_cfm() |
|  | CVE-2026-90030 | `b58e6200450d` | stable-queue | usb: dwc3: clear forceRM when issuing EndTransfer |
| does not build | CVE-2026-89739 | `9c855832790c` | stable-queue | usb: dwc3: gadget: Fix use-after-free in dwc3_gadget_free_endpoints due to race condition |

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 7.3 (base 7.3.7, `c75c928bb4af`)

Already in tree: 147

### Included (1)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-98941 | `40554d1221e3` | mainline | ext4: don't enable large folios on encrypted inodes |

### Not affected (reviewed) (7)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2025-68226 | `abd29b6e17a9` | mainline | smb: client: fix incomplete backport in cfids_invalidation_worker() — stable-only fix; no cfids_invalidation_worker(), laundromat worker drops the ref |
|  | CVE-2026-52945 | `168ee1549fa2` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `cfdb22762f90` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `42bc3f45425b` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `e94b369ff82f` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | mainline | mm/khugepaged: write all dirty file folios when collapsing — 044925f9b565 removed the nr_thps code |
|  | CVE-2026-98938 | `9a7931e847f3` | mainline | rust: irq: pass RegistrationInner as cookie to request_irq — 98c63ce4d760 removed RegistrationInner |
