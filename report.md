# Kernel security fast-track

**Events this run**

- added 6.18: 15 patch(es)
- added 6.12: 13 patch(es)
- added 6.1: 14 patch(es)
- retired 6.1: 2 patch(es) (landed upstream or superseded)

## 6.18 (base 6.18.71, `68322516d397`)

Already in tree: 152 · Other architectures (not built): 6 · cve/ backports no longer needed: 13

### Included (133)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157671 | `c9852b827150` | stable-queue | net/mlx5e: Drain pending hardware event work before freeing IPsec SA |
|  | CVE-2026-157667 | `a2966c7be52f` | stable-queue | vsock: only undo SS_CONNECTING when connect() fails |
|  | CVE-2026-157651 | `ba743a69106a` | stable-queue | net/mlx5e: Fix channel stall after NAPI moves to another CPU |
|  | CVE-2026-157649 | `fa381479d45d` | stable-queue | tls: avoid recursion in tls_rx_rec_wait() |
|  | CVE-2026-157628 | `39938b43216c` | stable-queue | net: update RX queue kobjects during device unregistration |
|  | CVE-2026-157601 | `ac39883b9532` | stable-queue | RDMA/bnxt_re: Bound FRMR page list by max_num_sg |
|  | CVE-2026-157600 | `d706625c62b4` | stable-queue | RDMA/irdma: Fix FRWR logic for PAGE_SIZE > 4K |
|  | CVE-2026-157599 | `cefc2270e42b` | stable-queue | RDMA/irdma: Fix paged PBLE and virtual AEQ for PAGE_SIZE > 4K |
|  | CVE-2026-157596 | `ab5389ccf8bc` | stable-queue | RDMA/irdma: Do not change mr->pd in driver during rereg_mr |
|  | CVE-2026-157587 | `12c45473dfe7` | stable-queue | bpf, sockmap: Reset the copy position when corking |
|  | CVE-2026-157582 | `0048086bd361` | stable-queue | bpf, sockmap: Clear the end mark of elements added by push and pop |
|  | CVE-2026-157580 | `997ca6555b9f` | stable-queue | RDMA/uverbs: Zero the QP attrs in ib_uverbs_query_qp |
|  | CVE-2026-157577 | `e510b597d8af` | stable-queue | scsi: ufs: mcq: Poll OCS after sq cleanup for device management commands |
|  | CVE-2026-161662 | `bd691dfae024` | stable-queue | ALSA: usx2y: Count completions apart from the URB array length |
|  | CVE-2026-157541 | `686b5f47f8cc` | stable-queue | net: stmmac: Clear DMA errors for multi-channel interrupts |
|  | CVE-2026-157530 | `cd057fd9c742` | stable-queue | amt: stop receiving before amt_dev_stop() tears down its state |
|  | CVE-2026-157529 | `5931fd2440de` | stable-queue | amt: fix use-after-free when a Membership Update re-arms a freed tunnel |
|  | CVE-2026-157528 | `b4fa7f8daed6` | stable-queue | amt: reject a gateway Query or Data from 0.0.0.0 before a relay is learned |
|  | CVE-2026-157527 | `8ddd3a1c207f` | stable-queue | amt: create relay tunnels only from authenticated Updates |
|  | CVE-2026-157496 | `f0872c44eda1` | stable-queue | ext4: skip eof zeroing when the zero range covers the eof block |
|  | CVE-2026-157483 | `c0c1d820ec64` | stable-queue | btrfs: fix loss of fsynced file after link into new dir and unlink |
|  | CVE-2026-157389 | `07b8608a4c35` | stable-queue | drm/amdgpu: unlink userptr bo_vas under the notifier_lock |
|  | CVE-2026-157381 | `8a37614bcd38` | stable-queue | drm/amdkfd: Correctly handle multi-xcc mqd size in CRIU restore |
|  | CVE-2026-156728 | `b40b739367e8` | stable-queue | xhci: sideband: check virt device under xhci lock when stopping endpoints |
|  | CVE-2026-146367 | `66553146ef02` | stable-queue | mm/hmm: account for subpage offsets in device-private PMDs |
|  | CVE-2026-146249 | `512bf5c2e57d` | stable-queue | drm/amdgpu: switch vm->tlb_seq to dma_fence_chain handling v4 |
|  | CVE-2026-97563 | `5be5bdda5863` | stable-queue | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-157846 | `b52d535e548a` | stable-queue | hwmon: (core) Only set show/store callbacks when permissions allow |
|  | CVE-2026-99586 | `84c6089a365f` | stable-queue | iommu/arm-smmu-v3: Handle ARM erratum for CONT under invalidation with SVA |
|  | CVE-2026-145929 | `a6b49d27c179` | mainline | KVM: arm64: Validate the offset to the mem access descriptor |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98824 | `6bdcdb31318c` | mainline | wifi: mac80211: validate TX status rate metadata |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-138833 | `d350956d829f` | mainline | proc/task_mmu: handle special PMDs in clear_refs and pagemap |
|  | CVE-2026-161729 | `90224f13bdc7` | mainline | bpf: Don't use an unset inner transport header |
|  | CVE-2026-43326 | `415cb193bb97` | claude | sched_ext: Fix SCX_KICK_WAIT deadlock by deferring wait to balance callback |
|  | CVE-2026-53106 | `350de5b8a9be` | claude | bpf: Do not allow deleting local storage in NMI |
|  | CVE-2026-63977 | `—` | claude | dpll: export __dpll_device_change_ntf() for use under dpll_lock |
|  | CVE-2026-63977 | `d733f519f644` | claude | dpll: zl3073x: use __dpll_device_change_ntf() and remove change_work |
|  | CVE-2026-68103 | `a609b6278bf3` | claude | drm/amdgpu: reject mapping a reserved doorbell to a new queue |
|  | CVE-2026-68103 | `—` | claude | drm/amdgpu: free queue when userq fence driver alloc fails |
|  | CVE-2026-68447 | `426ffae6ecc7` | claude | drm/amdkfd: clamp v9 CRIU control stack checkpoint copy to BO size |
|  | CVE-2026-74272 | `4dd86ca99ffc` | claude | cxl/region: Resolve region deletion races |
|  | CVE-2026-74354 | `80b89d0226a0` | claude | bpf: Take mmap_lock in zap_pages() |
|  | CVE-2026-74419 | `6e87001fe19f` | claude | accel/amdxdna: Adjust size for copy_to_user() |
|  | CVE-2026-74533 | `af24e338bf5d` | claude | Bluetooth: ISO: fix race of kfree vs kref_get_unless_zero |
|  | CVE-2026-89772 | `5376c9db4536` | claude | btrfs: write-protect folios during data writeback |
|  | CVE-2026-90098 | `b62793a7baee` | claude | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-90256 | `2b66c83ff175` | mainline | Bluetooth: L2CAP: use proto_lock for l2cap_data to fix l2cap_disconn_ind |
|  | CVE-2026-90320 | `2cf82b46d5e4` | claude | ocfs2: validate external xattr entries when reading metadata |
|  | CVE-2026-93047 | `fa98563ab00d` | claude | drm/v3d: Associate BOs with every job that accesses them |
|  | CVE-2026-93181 | `174f0582e38a` | claude | perf/x86/intel/uncore: Fix uncore_box ref/unref ordering |
|  | CVE-2026-98106 | `c4126f1db36e` | claude | drm/pagemap: Prevent double migration of device pages |
|  | CVE-2026-98153 | `—` | claude | nvme: set ns->head in nvme_alloc_ns_head |
|  | CVE-2026-98153 | `56e1c6bbe4bb` | claude | nvme: fix racy access to FDP placement id array |
|  | CVE-2026-98333 | `78183e833195` | claude | wifi: mac80211: reset the LED state when ifup fails |
|  | CVE-2026-98338 | `708f9d43d6a2` | claude | wifi: cfg80211: ibss: ref BSS entry for joined event |
|  | CVE-2026-98431 | `a44a3f175eae` | claude | RDMA/uverbs: Fix mmap_lock/disassociation_lock circular dependency |
|  | CVE-2026-98436 | `9480dd7ec3fc` | claude | accel/amdxdna: Disable device buffer exporting |
|  | CVE-2026-98444 | `ffb48dccce19` | claude | xfs: drop dquot flush lock when we can't find a buffer to flush |
|  | CVE-2026-98562 | `3173cba11701` | claude | net: libwx: fix races in Tx timestamp handling |
|  | CVE-2026-98589 | `a6c1edfbe240` | claude | bpf: Reject pkt arguments in mutating subprogs |
|  | CVE-2026-98617 | `b5d9e9d4d0c1` | claude | eth: fbnic: use the Rx queue napi pointer to find the napi vector |
|  | CVE-2026-98628 | `261b61d3735b` | claude | bpf: Make post-verification instruction rewrites killable |
|  | CVE-2026-98806 | `056994563935` | claude | octeontx2-pf: Fix aura BPID assignment when CONFIG_DCB is enabled |
|  | CVE-2026-98818 | `af2fb3ee6679` | claude | mm/slab: do not wake up kswapd in __kfree_rcu_sheaf() |
|  | CVE-2026-98926 | `8fa813b7fd1e` | claude | drm/amd/display: Remove sink usage from DPMS |
|  | CVE-2026-98951 | `59052a88ba5f` | claude | riscv: ptrace: Zero-initialize regset buffers before copyin |
|  | CVE-2026-90321 | `8914a3330b72` | claude | ocfs2: validate inline xattrs during inode block validation |
|  | CVE-2026-98815 | `—` | claude | nvme: add nvme_get_ns_head() |
|  | CVE-2026-98815 | `9952f3882ecb` | claude | nvme: fix cdev lifetime |
|  | CVE-2026-99151 | `55a67aa89342` | claude | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions |
|  | CVE-2026-98420 | `d7fd1f98607f` | claude | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-98124 | `448ba0ae65ca` | claude | smb/client: invalidate fscache for fallocate range operations |
|  | CVE-2026-72377 | `81e985b4c3a6` | claude | afs: Remove setting of AS_RELEASE_ALWAYS for symlinks and mountpoints |
|  | CVE-2026-98125 | `01261a6fa48b` | claude | smb/client: fix stale page cache in insert/collapse range |
|  | CVE-2026-98115 | `d12168084c8c` | claude | ksmbd: safely drain sessions during logoff |
|  | CVE-2026-98115 | `636abbe7a66d` | claude | ksmbd: fix sparc build with atomic work state |
|  | CVE-2026-99472 | `da260bcb56fe` | claude | KVM: pfncache: use a dedicated invalidation sequence for cache refresh |
|  | CVE-2026-139483 | `4c3cf4a8b150` | claude | wifi: mt76: serialize scan-link teardown with dev->mutex |
|  | CVE-2026-139483 | `49701802948a` | claude | wifi: mt76: keep beacons from queueing the scan work during an abort |
|  | CVE-2026-139435 | `b91a661514f3` | claude | block: unpin all pages of a bvec in bio_iov_iter_align_down() |
|  | CVE-2026-99934 | `085bb18a0b91` | claude | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-99975 | `10463bcd4349` | claude | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-139080 | `415ad9147484` | mainline | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-139079 | `33154da9f780` | claude | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-143420 | `773f2b9e3670` | claude | iommu/arm-smmu-v3: Support IDR5.DS and widen the TLBI SCALE field |
|  | CVE-2026-143420 | `26564d25cd81` | claude | iommu/arm-smmu-v3-iommufd: Reject unsupported bits in invalidation commands |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-143784 | `5beb86f98c3d` | claude | Bluetooth: L2CAP: return LE credits from recvmsg under the conn lock |
|  | CVE-2026-139738 | `4de5a8a0eddd` | claude | wifi: ath12k: fix DMA unwind for ext MSDU descriptor retry |
|  | CVE-2026-142930 | `6c40719489c8` | claude | wifi: ath12k: fix stale skb pointers after aligned TX payload shift |
|  | CVE-2026-139321 | `c6dc0a288d4e` | claude | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-139772 | `09351db90a28` | claude | sched/core: Don't proxy-exec unmatched cookie lock owners |
|  | CVE-2026-143261 | `309f7a5585ae` | claude | libfs: walk offset directories in offset order |
|  | CVE-2026-143060 | `20bed0d6ff62` | claude | ksmbd: evaluate the DACL in order for explicit access requests |
|  | CVE-2026-139165 | `a43e0718a4ab` | claude | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | claude | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-139296 | `f693030a187b` | claude | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-143728 | `3b112e854286` | claude | btrfs: fix a race between reflink and compressed writes |
|  | CVE-2026-139304 | `3e6d7522af2c` | claude | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-139310 | `070a96b2a98f` | claude | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-157452 | `ffe0f6f3e264` | claude | ALSA: core: seq: Fix race at SNDRV_SEQ_IOCTL_SET_QUEUE_TIMER ioctl |
|  | CVE-2026-139455 | `b72a03ebd958` | claude | cxl/core: Hold the dport host lock across dport lookup and use |
|  | CVE-2026-139565 | `db61b199031c` | claude | ice: extract __ice_vsi_free_stats() |
|  | CVE-2026-139565 | `ed3cbc4430c2` | claude | ice: extract ice_vsi_new_stat_arrays() |
|  | CVE-2026-139565 | `4425fa055c0d` | claude | ice: extract ice_vsi_get_num_qs() |
|  | CVE-2026-139565 | `66444f06a9fe` | claude | ice: rebuild ring stats arrays instead of reallocating them in place |
|  | CVE-2026-139565 | `f1c3b87896e6` | claude | ice: size ring stats arrays from the final queue count |
|  | CVE-2026-142815 | `0977715850ac` | claude | smb/server: introduce struct ksmbd_transport_write |
|  | CVE-2026-142815 | `49f6a485868e` | claude | smb/server: use MSG_EOR for async interim response |
|  | CVE-2026-142815 | `c0632d2010ff` | claude | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142815 | `146c3fc6540e` | claude | ksmbd: keep retry timeout clamp bounds constant |
|  | CVE-2026-143367 | `91068ed2d3ee` | claude | bpf, x86: Fix bpf_throw() in a prog with a private stack |
|  | CVE-2026-142814 | `14ad1f21fbf0` | claude | ksmbd: retry break notifications on another connection |
|  | CVE-2026-23295 | `1aa82181a3c2` | claude | accel/amdxdna: Fix dead lock for suspend and resume |
|  | CVE-2026-43174 | `75c299a917e4` | claude | io_uring/zcrx: reverse ifq refcount |
|  | CVE-2026-43174 | `5d540e450895` | claude | io_uring/zcrx: fix post open error handling |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-64160 | `4543a4d73794` | claude | netfs: Fix zeropoint update where i_size > remote_i_size |
|  | CVE-2026-64160 | `8cf8b5ae8e09` | claude | cifs: Fix undefined variables |
|  | CVE-2026-64160 | `117b8bbd2b80` | claude | netfs: Document the remote size member and its accessors |
|  | CVE-2026-74314 | `a3a81d247651` | claude | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-89584 | `14b007e17881` | claude | block: validate user space vectors during extraction |
|  | CVE-2026-98799 | `17637e1a581a` | claude | bpf: Skip detached progs in trampoline images that are still in use |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
|  | CVE-2026-98869 | `7ce090afbf72` | claude | bpf: Infer zext_dst based on static register liveness analysis |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | claude | drm/vc4: Disable the V3D interrupt across runtime suspend |
|  | CVE-2026-143299 | `e498eb93f961` | claude | virtio_ring: use shadow flags when detaching split descriptors |
|  | CVE-2026-143299 | `03f05c4eeb7b` | claude | virtio_ring: determine descriptor flags at one time |
|  | CVE-2026-99792 | `2ff3730998b0` | claude | smb/server: prevent file publication after tree disconnect |

### Needs a backport (28)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157839 | `e84bb99b8176` | stable-queue | tcp: fix IPv4/IPv6 type confusion on receive |
|  | CVE-2026-157765 | `838cc55b3c64` | stable-queue | KVM: arm64: nv: Update the shadow MMU's VMID for AT emulation |
|  | CVE-2025-71074 | `e5bf5ee26663` | mainline | functionfs: fix the open/removal races |
|  | CVE-2026-80899 | `c37460cd9b2f` | mainline | erofs: remove fscache backend entirely — Not worth a backport: the only upstream fix, c37460cd9b2f, removes the erofs fscache backend, and stable dropped it from the 6.18 queue because the feature is still in use; the only stable fix to the backend, the large folio race (d1079deec828), is already in 6.18.71 |
|  | CVE-2026-72377 | `81e985b4c3a6` | mainline | afs: Remove setting of AS_RELEASE_ALWAYS for symlinks and mountpoints |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-139204 | `d09c2aa3109f` | mainline | bpf: Track borrowed iterator results by default |
|  | CVE-2026-99873 | `1233dd17f99c` | mainline | drm/amdkfd: tear down KFD processes before early fini_sw on disconnect |
|  | CVE-2026-161623 | `23d96de472f7` | mainline | net: stmmac: re-apply taprio offload in __stmmac_open() and stmmac_resume() |
|  | CVE-2026-161622 | `1eebde8ecede` | mainline | Bluetooth: hci_core: Convert hci_conn flags to a bitmap |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-157509 | `4fec59cdc2f3` | mainline | sched_ext: Don't allow unlocked kfuncs from ops.dump() and ops.init_cids() |
|  | CVE-2026-161700 | `e6474ead54b8` | mainline | ptp: vmclock: keep the device state until the last file is closed |
|  | CVE-2026-157821 | `367972113065` | mainline | misc: fastrpc: fix init ordering race in rpmsg probe |
|  | CVE-2026-161600 | `2d03acea61cb` | mainline | idpf: keep the mailbox up while tearing down vports on shutdown |
|  | CVE-2026-157751 | `a190340ae1fb` | mainline | idpf: fix use-after-free in the PTP auxiliary worker |
|  | CVE-2026-157817 | `19b83abcff62` | mainline | virtiofs: fix forget leak on submount unmount |
|  | CVE-2026-146259 | `7d285192e0dd` | mainline | smb: smbdirect: don't post a partial PDU after a send error |
|  | CVE-2026-146267 | `3258f5edc094` | mainline | smb: smbdirect: introduce smbdirect_connection_invalidate_rkey() and its logic |
|  | CVE-2026-146257 | `6fea946cc9b6` | mainline | smb: smbdirect: don't let MR work requests miss the QP drain |
|  | CVE-2026-161733 | `869dfd99deef` | mainline | smb: smbdirect: don't let the connection setup overwrite a teardown status |
|  | CVE-2026-146264 | `889adf190f6b` | mainline | smb: smbdirect: don't deregister an MR before its registration completed |
|  | CVE-2026-161608 | `dd909128b1cd` | mainline | fsverity: Hold inode lock while building the Merkle tree |
|  | CVE-2026-157734 | `2204ee09145a` | mainline | kernfs: RCU free a new node that was already in the idr |
|  | CVE-2026-157732 | `3bbf289036b5` | mainline | fs/ntfs3: fix double ni_unlock() in ntfs_readdir() |
|  | CVE-2026-157707 | `484e57d2728c` | mainline | tcp: fix divide by zero in tcp_rcvbuf_grow() |
|  | CVE-2026-157704 | `ddb375d2ea5f` | mainline | drm/xe/guc: Restore TDR timeout when resubmitting jobs after GT reset |

### Needs a backport, low priority (no Armbian config builds the code) (5)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-139774 | `6a1f6cb7593a` | mainline | accel/amdxdna: Fix possible use-after-free when freeing device BO |
|  | CVE-2026-139671 | `f2751f8754ae` | mainline | accel/amdxdna: do not warn when a sync request is rejected |
|  | CVE-2026-139434 | `3e32932d3626` | mainline | accel/amdxdna: Reject device heap BO when dev_mem_size is not set |
|  | CVE-2026-139402 | `a80597900b8a` | mainline | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-157777 | `e8a4c8ce53b5` | mainline | drm/amdkfd: reject KFD fd inherited across execve |

### Not affected per work package (needs review) (2)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |
|  | CVE-2026-139251 | `9b5ce4345bf4` | mainline | sched_ext: Use irq_work for deferred actions with proxy execution |

### Not affected (reviewed) (38)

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
|  | CVE-2026-72210 | `18760a74ef7c` | mainline | ntfs: fix off-by-one in mapping pairs decoding bounds checks — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-72200 | `ec4f061f2219` | mainline | ntfs: detect mapping-pairs LCN accumulator overflow — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-74342 | `6cccc49b027c` | mainline | kernfs: link kn to its parent before the LSM init hook — needs the per-sb xattr cache 12e9e3cd03b5, not in 6.18 |
|  | CVE-2026-72198 | `097cdfd0a55d` | mainline | ntfs: reject non-resident records for resident-only attributes — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-68086 | `044925f9b565` | mainline | mm: fs: remove filemap_nr_thps*() functions and their users — fix already in 6.18.39 as 1c2672781b1b |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | mainline | mm/khugepaged: write all dirty file folios when collapsing — fix already in 6.18.39 as 1c2672781b1b |
|  | CVE-2026-98938 | `98c63ce4d760` | mainline | rust: irq: make Registration compatible with lifetime-bound drivers — fix already in 6.18.y as 8f317daa50fe |
|  | CVE-2026-89862 | `0fb52cc63246` | mainline | scsi: qla2xxx: Fix BSG job leak on validate flash image error path — qla28xx_validate_flash_image() (d74181ca110e) not in 6.18 |
|  | CVE-2026-89611 | `a83e82b0ec3a` | mainline | ntfs: validate non-resident attribute offsets — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-89610 | `fea9e4488f38` | mainline | ntfs: verify run length exceeding volume boundary — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-98144 | `7e33ba3a1d48` | mainline | accel/amdxdna: put the chained BO when its mapping fails — vmap failure branch (d76856beb4a4) not in 6.18; get_obj maps and drops ref itself |
|  | CVE-2026-89632 | `05f78e6cf34e` | mainline | smb: client: fix use-before-check of ReparseDataLength in reparse_buf_ptr() — 6.18 checks the length before it reads it |
|  | CVE-2026-89630 | `ba22f575de9d` | mainline | smb: client: restore the data_offset bound in is_valid_oplock_break() — 6.18 is_valid_oplock_break() still subtracts smb_buf_length; 83bfbd0bb902 only partly backported |
|  | CVE-2026-98250 | `f76017a7663c` | mainline | nfsd: fix handling of NFSEXP_PNFS in the netlink codepath — nfsd_nl_parse_one_export() (912fc994b920) not in 6.18; svc_export_parse() already checks NFSEXP_PNFS |
|  | CVE-2026-139547 | `c7cd8be3d72f` | mainline | bpf: arena: Allocate the fault-in page outside the lock — arena_vm_fault() in 6.18 takes the arena->lock mutex and may reclaim; the bug comes with b8467290edab (raw_res_spin_lock), not in 6.18 |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — active ns refcount (3a18f809184b) not in 6.18; put_nsproxy() is plain refcount |
|  | CVE-2026-145952 | `dbde656f2f7a` | mainline | NFSv4/flexfiles: Hold a device node reference for layoutstats encoding — mirror_ds is set once (cmpxchg from NULL) and put only in ff_layout_free_mirror(); the layoutstats mirror ref pins it; the CHANGE re-point (d599d14a2d73) is not in this series |
|  | CVE-2026-98938 | `9a7931e847f3` | mainline | rust: irq: pass RegistrationInner as cookie to request_irq — fix already in 6.18.y as 8f317daa50fe |
|  | CVE-2026-142911 | `4025185cf953` | mainline | iomap: follow the alignment requirement for iomap_dio_hole_iter() — no filesystem in 6.18 passes IOMAP_DIO_FSBLOCK_ALIGNED, so the fixed path is never taken |
|  | CVE-2026-100007 | `5d0e57ea8e37` | mainline | ntfs: persist the dirty state after the final put_super() commits — fs/ntfs (classic) not in 6.18; removed in 6.9 |
|  | CVE-2026-146061 | `3f5836568741` | mainline | ntfs: bound the adjacent cluster in MFT bitmap extension — fs/ntfs (classic) not in 6.18; removed upstream and back only with 1e9ea7e04472 |
|  | CVE-2026-146155 | `8506a8031ebf` | mainline | ntfs: validate and reserve bad clusters at mount — fs/ntfs (classic) not in 6.18; removed upstream and back only with 1e9ea7e04472 |
|  | CVE-2026-143085 | `9ce6fca02867` | mainline | sched_ext: Fix stale pick when the donor changes during dispatch — the race needs proxy execution together with sched_ext, allowed only by c6fe97c34a1a, not in 6.18; 6.18 init/Kconfig still has SCHED_PROXY_EXEC depends on !SCHED_CLASS_EXT |
|  | CVE-2026-157687 | `689dfffc33af` | mainline | arm64: dts: qcom: agatti: Make the ADSP remote heap no-map — qcm2290.dtsi in 6.18 has no adsp-rpc-remote-heap, reusable or fastrpc node; the other remote heap nodes are already no-map |
|  | CVE-2026-146287 | `224b44824737` | mainline | mptcp: don't charge a shared page twice at accept() — mptcp_graft_subflows()/__mptcp_inherit_memcg() (68c7c3867145) not in 6.18; __inet_accept() does no memcg charge |
|  | CVE-2026-146381 | `b788bedeca21` | mainline | PCI/sysfs: Fix pci_write_legacy_io() lockdown checking — __pci_legacy_is_visible() not in 6.18; pci_write_legacy_io() already has the lockdown check (3556caa31a2b) |

### cve/ backport of a fix stable dropped from this series (4)

| CVE | Upstream | Backport | Dropped from the stable queue |
|---|---|---|---|
| CVE-2026-98444 | `ffb48dccce19` | cve/CVE-2026-98444/6.18 | 2026-10-03T01:29:30Z xfs-drop-dquot-flush-lock-when-we-can-t-find-a-buffer-to-flush.patch (stable-queue 33b7fa26a38a) |
| CVE-2026-143261 | `309f7a5585ae` | cve/CVE-2026-143261/6.18 | 2026-12-11T15:44:10Z libfs-walk-offset-directories-in-offset-order.patch (stable-queue 02a60b776e41) |
| CVE-2026-89584 | `14b007e17881` | cve/CVE-2026-89584/6.18 | 2026-09-09T13:13:43Z block-validate-user-space-vectors-during-extraction.patch (stable-queue 3b8ba4e76357) |
| CVE-2026-143299 | `e498eb93f961` | cve/CVE-2026-143299/6.18 | 2026-12-11T10:48:54Z virtio_ring-use-shadow-flags-when-detaching-split-de.patch (stable-queue 5adf12246e1c) |

The backport stays in the set. Read the reason in the stable-queue commit and check that the backport does not bring the same problem.

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 6.12 (base 6.12.124, `09a2004a9152`)

Already in tree: 137 · Other architectures (not built): 24 · cve/ backports no longer needed: 8

### Included (375)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157813 | `8d1019d3c3b8` | stable-queue | firewire: ohci: Cancel isochronous work before freeing context |
|  | CVE-2026-157812 | `ba86e97e95be` | stable-queue | s390/tape: Cancel delayed work on device removal |
|  | CVE-2026-157809 | `ddee1e5c8c39` | stable-queue | i2c: imx: do not carry the interrupt status over to the next transfer |
|  | CVE-2026-157808 | `a73c61c59bf9` | stable-queue | i2c: mediatek: reset hardware before unmapping and freeing DMA buffers |
|  | CVE-2026-157807 | `64d3fa5a315e` | stable-queue | i2c: mxs: terminate and unmap DMA before releasing bounce buffer |
|  | CVE-2026-157805 | `8ce544de43bf` | stable-queue | vdpa/mlx5: Bound the KLM count of the user MR |
|  | CVE-2026-161619 | `e0559bc12122` | stable-queue | gpiolib: acpi: Hold gpio_device reference in acpi_dev_gpio_irq_wake_get_by() |
|  | CVE-2026-98813 | `ab39974240a0` | stable-queue | bpf: Hold map BTF for the memory allocator destructor record |
|  | CVE-2026-157427 | `5024fac61bb1` | stable-queue | scsi: target: core: Reject emulated data-in commands with a data-out buffer |
|  | CVE-2026-157495 | `2cfcd9fa8734` | stable-queue | ext4: return an error when a journal block is not mapped |
|  | CVE-2026-157400 | `1c986bc5918c` | stable-queue | drm/v3d: Fix double free of query arrays on parse failure |
|  | CVE-2026-157378 | `5935007cb104` | stable-queue | drm/amdkfd: invalidate destroyed events and track all active waiters |
|  | CVE-2026-156730 | `a8e5706313d8` | stable-queue | xhci: fix use-after-free for errors mid TD on empty halted rings |
|  | CVE-2026-146247 | `52424a7805a0` | stable-queue | thermal: sysfs: take the zone lock in the tzp attribute handlers |
|  | CVE-2026-146243 | `cd045136b894` | stable-queue | lsm: don't call d_path() when current->fs is NULL |
|  | CVE-2026-146386 | `a559f93c5719` | stable-queue | tracing: Sync and disable fsnotify_work before removing trace instance |
|  | CVE-2026-157486 | `6b456f4640f5` | stable-queue | btrfs: fix a livelock in wait_for_commit() on PREEMPT_RT |
|  | CVE-2026-157476 | `b2b011d3d9cd` | stable-queue | sched_ext: Fix unbounded format string reads in the bstr kfuncs |
|  | CVE-2026-146254 | `8c8dc4ec717f` | stable-queue | sched_ext: Don't enable or disable a task being forked on class changes |
|  | CVE-2026-157403 | `78fe71a32cce` | stable-queue | gpiolib: fix kfree() of an error pointer in for_each_hwgpio_in_range() |
|  | CVE-2026-157493 | `f62b22b69aef` | stable-queue | ext4: free fast commit replay state on failed mounts |
|  | CVE-2026-157505 | `cd169c27f0ab` | stable-queue | ext4: track zeroed out blocks of unwritten extents for fast commit |
|  | CVE-2026-157485 | `71d71bd5f9d0` | stable-queue | btrfs: fix double release of data space on failed direct IO COW write |
|  | CVE-2026-157491 | `180354ab292f` | stable-queue | ext4: drop extra ea_inode ref in cached-block reuse path |
|  | CVE-2026-157478 | `d2583cb03113` | stable-queue | sched/deadline: Clear stale rq->dl_server when core-sched replaces a pick |
|  | CVE-2026-157482 | `8e156b9218f9` | stable-queue | sched_ext: Don't route tasks to SCX before __scx_enabled is fully patched |
|  | CVE-2026-157474 | `db75368a8696` | stable-queue | rust: bindgen: Preserve sched_statistics alignment |
|  | CVE-2026-157448 | `c781fc329528` | stable-queue | can: isotp: use a private mutex instead of lock_sock() |
|  | CVE-2026-157446 | `f7c5b6e19684` | stable-queue | can: raw: use a private mutex instead of lock_sock() |
|  | CVE-2026-157444 | `bcea265a4c04` | stable-queue | can: bcm: use a private mutex instead of lock_sock() |
|  | CVE-2026-157417 | `878c885830ef` | stable-queue | dma-buf/dma-fence: Prevent misordering for error checks |
|  | CVE-2026-157407 | `93552fdc4a40` | stable-queue | gpiolib: let the character device free its IRQs first on chip removal |
|  | CVE-2026-146251 | `00fdbd466ed9` | stable-queue | gpio: tps65910: Fix firmware node reference count underflow |
|  | CVE-2026-146250 | `8edce2e7f1d2` | stable-queue | gpio: arizona: Fix firmware node reference count underflow |
|  | CVE-2026-157366 | `a18ae57cfd01` | stable-queue | drm/sched: Prevent overwrite of non-existing timestamp |
|  | CVE-2026-157365 | `e825028ae19d` | stable-queue | drm/xe/sa: allow callers to specify interruptible suballocator waits |
|  | CVE-2026-157363 | `9f2f8677e35a` | stable-queue | drm/xe/vm: restore userptr invalidations on VMA op unwind |
|  | CVE-2026-157350 | `8709574b0389` | stable-queue | usb: gadget: uvc: fix dwFrameInterval array leak on frame removal |
|  | CVE-2026-161664 | `e1af5eba00a4` | stable-queue | usb: gadget: r8a66597: free the IRQ before deleting the timer |
|  | CVE-2026-156722 | `65f634533c8e` | stable-queue | thunderbolt: Keep the USB4 port when component_add() fails |
|  | CVE-2026-156712 | `19a98978259e` | stable-queue | fuse: don't truncate under a shared inode lock in fuse_direct_IO() |
|  | CVE-2026-146245 | `22767ac8b0a5` | stable-queue | fuse: refuse kernel-internal files as passthrough backing files |
|  | CVE-2026-139188 | `c6648c9f3b51` | stable-queue | net: harden qdisc_pkt_len_segs_init() against malicious GSO packets |
|  | CVE-2026-161615 | `0fba90969c68` | stable-queue | can: gw: reject frame format changes in UID updates |
|  | CVE-2026-161614 | `9b66149381eb` | stable-queue | can: j1939: fix "struct j1939_ecu" refcount leak |
|  | CVE-2026-161612 | `ee553219316d` | stable-queue | Drivers: hv: util: Fix transport teardown on util_probe() failure |
|  | CVE-2026-161605 | `d80805f5e466` | stable-queue | platform/loongarch: laptop: Fix backlight device lifetime on unload |
|  | CVE-2026-161601 | `4ab1095faaae` | stable-queue | idpf: ignore link events once removal has started |
|  | CVE-2026-161599 | `05a86b7a2153` | stable-queue | gpio: davinci: Validate ngpio against MAX_REGS_BANKS in davinci_gpio_probe() |
|  | CVE-2026-161598 | `1538059fcfef` | stable-queue | gpio: grgpio: compare the irqmap size with the number of entries used |
|  | CVE-2026-161597 | `d001dd2545e7` | stable-queue | gpio: grgpio: reject irqmap values outside the uirqs array |
|  | CVE-2026-161596 | `567d998a3eca` | stable-queue | gpio: nomadik: fix line label leak in nmk_gpio_dbg_show_one() |
|  | CVE-2026-161595 | `9c028d8718fc` | stable-queue | gpio: pcie-idio-24: Fix COS_ENABLE_RISING bit definition |
|  | CVE-2026-157849 | `90c87ac3faf1` | stable-queue | gpiolib: Avoid undersized array bitmap in set fastpath |
|  | CVE-2026-157848 | `4e0acf8baf5f` | stable-queue | hwmon: (adt7462) Handle TOCTOU in fan_show() |
|  | CVE-2026-157845 | `06a514a3a800` | stable-queue | hwmon: (lm93) fix out-of-bounds read of lm93_interval_map |
|  | CVE-2026-157844 | `4ed2256743af` | stable-queue | hwmon: (max6639) Fix NULL pointer dereference in suspend/resume |
|  | CVE-2026-157832 | `45bacdddb52a` | stable-queue | net: x25: serialize route updates with device teardown |
|  | CVE-2026-157831 | `bce99a83cb7e` | stable-queue | vhost-vdpa: use vma_lookup() in vhost_vdpa_va_map() |
|  | CVE-2026-157829 | `3b6bee7159cf` | stable-queue | splice: clamp an over-reported sendmsg result in splice_to_socket() |
|  | CVE-2026-157828 | `af992e15b9c0` | stable-queue | splice: also clear FMODE_NOWAIT for io_uring splice and sendfile |
|  | CVE-2026-157637 | `5fa1d7b4f529` | stable-queue | tcp: Don't queue skb to listener's backlog. |
|  | CVE-2026-99380 | `83d0d5e0ca22` | stable-queue | smb: client: validate NT transaction response layout and offsets |
|  | CVE-2026-161646 | `ba6618a1e7c0` | stable-queue | phy: exynos5-usbdrd: Use dynamic phy_cfg size to prevent OOB access |
|  | CVE-2026-146273 | `fecd3599f212` | stable-queue | ksmbd: ignore the allocation size create context on a read-only share |
|  | CVE-2026-157544 | `1f150a0bb8a1` | stable-queue | Bluetooth: hci_conn: Free the unset handle when adding a connection fails |
|  | CVE-2026-157822 | `56abe5c17b4d` | stable-queue | Bluetooth: hci_conn: Refuse new connections once HCI_UP is cleared |
|  | CVE-2026-146324 | `49a768272ae1` | stable-queue | nvme: limit Write Zeroes to 65536 logical blocks |
|  | CVE-2026-146353 | `5c49f10c44a5` | stable-queue | Input: stinger - zero-initialise driver state in stinger_connect() |
|  | CVE-2026-146242 | `2caf66eca1bc` | stable-queue | can: bcm: do not remove the procfs entry in bcm_notify() |
|  | CVE-2026-146303 | `f116b7202308` | stable-queue | misc: fastrpc: avoid duplicate DMA mappings in fastrpc_create_maps() |
|  | CVE-2026-161744 | `e8ac43ce9e5e` | stable-queue | misc: fastrpc: remove dead context drain in fastrpc_user_free() |
|  | CVE-2026-157820 | `28b1f55cba43` | stable-queue | misc: fastrpc: fix context leak and hang on signal-interrupted invoke |
|  | CVE-2026-161668 | `3552d128d3d3` | stable-queue | memstick: r592: shut down the detect timer on removal |
|  | CVE-2026-146327 | `083775310ce4` | stable-queue | nvme-multipath: delete the ANATT timer after draining ana_work |
|  | CVE-2026-157819 | `9ac1ad9f9554` | stable-queue | nvmem: retain the provider node until device release |
|  | CVE-2026-146328 | `d2590da0412e` | stable-queue | nvme-fcloop: initialize port structures before publishing them |
|  | CVE-2026-146385 | `26ad5e531d98` | stable-queue | uprobes: Skip remove_breakpoint() if UPROBE_COPY_INSN is not set |
|  | CVE-2026-146319 | `fc4ad1758331` | stable-queue | virtiofs: fix lost wakeup on a full virtqueue |
|  | CVE-2026-157818 | `af26326fe131` | stable-queue | virtiofs: fix DAX range leak on unmount |
|  | CVE-2026-161641 | `0311dc00b4c1` | stable-queue | mptcp: pm: kernel: c-flag: keep local_addr_used in sync |
|  | CVE-2026-157816 | `7985dcee602d` | stable-queue | watchdog: dw_wdt: manage reset line during system suspend/resume |
|  | CVE-2026-157815 | `dbece9ccb781` | stable-queue | watchdog: dw_wdt: Guard shared IRQ handler during system suspend and resume |
|  | CVE-2026-157804 | `a26b96820b36` | stable-queue | vdpa/mlx5: Fix error cleanup when VQ setup fails in .dev_add |
|  | CVE-2026-157803 | `13fabb442657` | stable-queue | vdpa/mlx5: Don't flush the workqueue under reslock |
|  | CVE-2026-157794 | `2af50f4fd55a` | stable-queue | pmdomain: starfive: Fix potential stale domains on probe failure |
|  | CVE-2026-157792 | `321505360ca3` | stable-queue | pmdomain: actions: Fix potential stale domains on probe failure |
|  | CVE-2026-157791 | `c352eff001cd` | stable-queue | pmdomain: arm: Unregister SCPI domains on removal |
|  | CVE-2026-157790 | `f7185c1b07dc` | stable-queue | pmdomain: imx8mp-blk-ctrl: fix suspend/resume order |
|  | CVE-2026-157781 | `ef5aea4d0185` | stable-queue | drm/amd/display: Give an unallocated MST payload no old time slots |
|  | CVE-2026-157776 | `d2000735150e` | stable-queue | ARM: 9527/1: nwfpe: use task_pt_regs() to find user registers |
|  | CVE-2026-157774 | `b627ad506463` | stable-queue | KVM: x86: Don't fall back to hrtimer when switching from hrtimer to hv timer |
|  | CVE-2026-157773 | `3392dfdf8658` | stable-queue | KVM: x86: Force one-shot if the guest puts the local APIC timer into a reserved mode |
|  | CVE-2026-157772 | `ea0a7cfb015b` | stable-queue | KVM: x86: Cancel the HV timer when updating the divide count |
|  | CVE-2026-157752 | `968c6a5a7d83` | stable-queue | idpf: Fix vport IRQ name leak on request failure |
|  | CVE-2026-157749 | `4f4cc34b3d23` | stable-queue | vfio/ccw: Flush notoper_work before returning from reset |
|  | CVE-2026-157748 | `c187bb58a2ca` | stable-queue | ASoC: fsl_sai: Enter cache-only mode before disabling clocks |
|  | CVE-2026-157747 | `035e85510185` | stable-queue | macvlan: reset conntrack on broadcast delivery |
|  | CVE-2026-157746 | `4e517da1a675` | stable-queue | accel/qaic: hold dma_resv lock when mapping imported buffers |
|  | CVE-2026-157744 | `164ea2714c8c` | stable-queue | drm/i915/perf: Enable the stream before installing its fd |
|  | CVE-2026-157743 | `cdf370cd9feb` | stable-queue | drm/i915/perf: Remove sysfs group on OA config idr_alloc() failure |
|  | CVE-2026-157739 | `3626f6e14648` | stable-queue | tcp: Don't allow changing l3mdev between bind() and listen(). |
|  | CVE-2026-157738 | `c104c8e6afc3` | stable-queue | tcp: Use icsk_bind_hash->l3mdev in __inet_bhash2_update_saddr() and __inet_inherit_port(). |
|  | CVE-2026-157737 | `5ba85acbb577` | stable-queue | tcp: Fix MTU probe with zerocopy or devmem skb. |
|  | CVE-2026-157736 | `5be101d64ca8` | stable-queue | perf/x86/intel/uncore: Fix use-after-free in uncore_type_exit() |
|  | CVE-2026-157735 | `868e8aec9a06` | stable-queue | kernfs: deactivate a new node before publishing its id |
|  | CVE-2026-157731 | `8412bb8e2667` | stable-queue | fs: order the i_readcount increment before the break_lease() check |
|  | CVE-2026-157730 | `e433a92d8656` | stable-queue | tsacct: don't read the leader of a reaped thread |
|  | CVE-2026-157729 | `9645b27aa1f2` | stable-queue | block: drop the claim on a rejected write open by path |
|  | CVE-2026-157727 | `98ef9df1c031` | stable-queue | kernfs: fix a race on the count of mmapped files |
|  | CVE-2026-157726 | `4ad0bfe9eb2d` | stable-queue | tls: fix length underflow in tls_enc_record() |
|  | CVE-2026-157725 | `f6e87caf0e30` | stable-queue | tun: disallow CAIF and InfiniBand link types in TUNSETLINK |
|  | CVE-2026-157724 | `1bb44bc0dbf2` | stable-queue | net/sched: taprio: fix race between taprio_change() and advance_sched() |
|  | CVE-2026-157723 | `3eebbf8fa996` | stable-queue | veth: order rx_notify_masked store before __napi_schedule() |
|  | CVE-2026-157722 | `d8dc2869c0cb` | stable-queue | veth: order rx_notify_masked store in the veth_poll() re-arm path |
|  | CVE-2026-157720 | `a219d9ce3b85` | stable-queue | net/packet: reject MSG_SPLICE_PAGES in tpacket_snd() |
|  | CVE-2026-157719 | `27791b886049` | stable-queue | gpio: uniphier: Use raw spinlock for register updates |
|  | CVE-2026-157717 | `b8803d4874ac` | stable-queue | tap: clamp zero-copy copylen to remaining payload length |
|  | CVE-2026-157714 | `8781069abd89` | stable-queue | net/sched: protect indev name lookup with RCU |
|  | CVE-2026-157713 | `11c49aab6956` | stable-queue | vlan: Inherit rx_uses_md_dst in the MACsec offload ops |
|  | CVE-2026-157708 | `41c6ccdec670` | stable-queue | veth: wait for in-flight XDP before unregistering rxq with GRO on |
|  | CVE-2026-157706 | `165445225ae2` | stable-queue | tcp: fall back to a copy at the folio refcount limit |
|  | CVE-2026-157705 | `f1dc90163e7e` | stable-queue | tipc: fix memory leak in tipc_node_xmit() |
|  | CVE-2026-157703 | `d36794e01533` | stable-queue | nospec: hide the resulting array index mask from the compiler too |
|  | CVE-2026-157680 | `35c42b20ac87` | stable-queue | wifi: mac80211: clear the MBSSID options when starting an AP fails |
|  | CVE-2026-157671 | `c9852b827150` | stable-queue | net/mlx5e: Drain pending hardware event work before freeing IPsec SA |
|  | CVE-2026-157667 | `a2966c7be52f` | stable-queue | vsock: only undo SS_CONNECTING when connect() fails |
|  | CVE-2026-157661 | `5e5ef708e7ca` | stable-queue | tcp: Pass inet_sdif() to __inet_lookup_established() in tcp_v4_err(). |
|  | CVE-2026-157649 | `fa381479d45d` | stable-queue | tls: avoid recursion in tls_rx_rec_wait() |
|  | CVE-2026-157630 | `a21be382802e` | stable-queue | bnxt_en: stop DMA before releasing rings the firmware did not free |
|  | CVE-2026-157629 | `1bea2c32f236` | stable-queue | bnxt_en: refuse to open a device with stopped DMA |
|  | CVE-2026-157628 | `39938b43216c` | stable-queue | net: update RX queue kobjects during device unregistration |
|  | CVE-2026-157616 | `d4cfe088dab7` | stable-queue | perf: Robustify perf_ctx_{dis,en}able() vs EVENT_FLAGS |
|  | CVE-2026-157601 | `ac39883b9532` | stable-queue | RDMA/bnxt_re: Bound FRMR page list by max_num_sg |
|  | CVE-2026-157600 | `d706625c62b4` | stable-queue | RDMA/irdma: Fix FRWR logic for PAGE_SIZE > 4K |
|  | CVE-2026-157599 | `cefc2270e42b` | stable-queue | RDMA/irdma: Fix paged PBLE and virtual AEQ for PAGE_SIZE > 4K |
|  | CVE-2026-157596 | `ab5389ccf8bc` | stable-queue | RDMA/irdma: Do not change mr->pd in driver during rereg_mr |
|  | CVE-2026-157587 | `12c45473dfe7` | stable-queue | bpf, sockmap: Reset the copy position when corking |
|  | CVE-2026-157582 | `0048086bd361` | stable-queue | bpf, sockmap: Clear the end mark of elements added by push and pop |
|  | CVE-2026-157580 | `997ca6555b9f` | stable-queue | RDMA/uverbs: Zero the QP attrs in ib_uverbs_query_qp |
|  | CVE-2026-157577 | `e510b597d8af` | stable-queue | scsi: ufs: mcq: Poll OCS after sq cleanup for device management commands |
|  | CVE-2026-161662 | `bd691dfae024` | stable-queue | ALSA: usx2y: Count completions apart from the URB array length |
|  | CVE-2026-157541 | `686b5f47f8cc` | stable-queue | net: stmmac: Clear DMA errors for multi-channel interrupts |
|  | CVE-2026-157530 | `cd057fd9c742` | stable-queue | amt: stop receiving before amt_dev_stop() tears down its state |
|  | CVE-2026-157529 | `5931fd2440de` | stable-queue | amt: fix use-after-free when a Membership Update re-arms a freed tunnel |
|  | CVE-2026-157528 | `b4fa7f8daed6` | stable-queue | amt: reject a gateway Query or Data from 0.0.0.0 before a relay is learned |
|  | CVE-2026-157527 | `8ddd3a1c207f` | stable-queue | amt: create relay tunnels only from authenticated Updates |
|  | CVE-2026-161749 | `fa472d53d9b7` | stable-queue | tcp: clamp RTT samples in tcp_rtt_estimator() |
|  | CVE-2026-157483 | `c0c1d820ec64` | stable-queue | btrfs: fix loss of fsynced file after link into new dir and unlink |
|  | CVE-2026-157452 | `ffe0f6f3e264` | stable-queue | ALSA: core: seq: Fix race at SNDRV_SEQ_IOCTL_SET_QUEUE_TIMER ioctl |
|  | CVE-2026-157451 | `0d5c19158682` | stable-queue | ALSA: ctxfi: wait for a running system-timer callback in the free path |
|  | CVE-2026-157432 | `fb8fd1da808f` | stable-queue | scsi: target: core: Compare all six ISID bytes when identifying a nexus |
|  | CVE-2026-157413 | `e4284bb8eb05` | stable-queue | tee: shm: don't warn on an oversized page array in register_shm_helper() |
|  | CVE-2026-157387 | `affd5345aa4f` | stable-queue | drm/amdkfd: Fix a race issue at svm_migrate_copy_to_ram() error path |
|  | CVE-2026-157382 | `e88805eec297` | stable-queue | drm/amdkfd: Swap order of svm_range_dma_unmap_dev and migrate_vma_finalize |
|  | CVE-2026-157381 | `8a37614bcd38` | stable-queue | drm/amdkfd: Correctly handle multi-xcc mqd size in CRIU restore |
|  | CVE-2026-146289 | `0d3e282cfc35` | stable-queue | mptcp: limit an orphan probing a zero window |
|  | CVE-2026-146288 | `8d0127f2d6f4` | stable-queue | mptcp: count orphans as TCP does |
|  | CVE-2026-146266 | `108fabae9ab2` | stable-queue | smb: smbdirect: use separate cqes for MR registration and invalidation |
|  | CVE-2026-146263 | `bb1a167d17eb` | stable-queue | smb: smbdirect: don't expose DMA addresses as iova of our MRs |
|  | CVE-2026-146249 | `512bf5c2e57d` | stable-queue | drm/amdgpu: switch vm->tlb_seq to dma_fence_chain handling v4 |
|  | CVE-2026-97565 | `e6142a8bfc23` | stable-queue | smb: client: reject short READ responses in CIFSSMBRead() |
|  | CVE-2026-97563 | `5be5bdda5863` | stable-queue | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-157839 | `e84bb99b8176` | stable-queue | tcp: fix IPv4/IPv6 type confusion on receive |
|  | CVE-2026-157834 | `09462829c7cb` | stable-queue | mm/huge_memory: order the MMF_HUGE_ZERO_FOLIO test before the huge_zero_folio load |
|  | CVE-2026-161607 | `4ac90b9c4e94` | stable-queue | kernfs: check the active count only before a node's first activation |
|  | CVE-2026-157847 | `cdf37e29ae89` | stable-queue | hwmon: (aspeed-pwm-tacho) init cooling device before publishing |
|  | CVE-2026-157843 | `d6353831588b` | stable-queue | hwmon: (npcm750-pwm-fan) Allocate persistent IRQ names |
|  | CVE-2026-157701 | `c71970a5af4a` | stable-queue | iomap: only poll direct I/O that is a single bio |
|  | CVE-2026-157793 | `c98b3663acd3` | stable-queue | pmdomain: ti: Unregister TI SCI power domains on removal |
|  | CVE-2026-157783 | `41f000256e95` | stable-queue | drm/nouveau/bar: order BAR2 WC writes before the GSP-RM flush read |
|  | CVE-2026-161618 | `c4c0e59c6b75` | stable-queue | net: skbuff: limit folio refcount when rearranging skb frags |
|  | CVE-2026-157775 | `b8d5fa9aed0d` | stable-queue | KVM: x86/mmu: Allocate shadow paging metadata under slots_lock, not slots_arch_lock |
|  | CVE-2026-157771 | `69d2d6dede2d` | stable-queue | KVM: arm64: Do not free split_page_cache in kvm_arch_flush_shadow_all() |
|  | CVE-2026-157770 | `fb92b5981ae3` | stable-queue | KVM: arm64: Fix THP block mapping when the PMD level is folded |
|  | CVE-2026-157765 | `838cc55b3c64` | stable-queue | KVM: arm64: nv: Update the shadow MMU's VMID for AT emulation |
|  | CVE-2026-157846 | `b52d535e548a` | stable-queue | hwmon: (core) Only set show/store callbacks when permissions allow |
|  | CVE-2026-157768 | `5dad65aaafc6` | stable-queue | KVM: arm64: Load no-access permissions when S1PIE or S1POE is hidden |
|  | CVE-2026-99381 | `531aa4239b0d` | stable-queue | smb: client: reject short or out-of-range FIND response parameters |
|  | CVE-2026-99586 | `84c6089a365f` | stable-queue | iommu/arm-smmu-v3: Handle ARM erratum for CONT under invalidation with SVA |
|  | CVE-2025-71302 | `efe24898485c` | mainline | drm/panthor: fix for dma-fence safe access rules |
|  | CVE-2026-43369 | `062ea905fff7` | mainline | drm/amd: Fix NULL pointer dereference in device cleanup |
|  | CVE-2026-98376 | `593980175389` | mainline | bpf: Use array_map_meta_equal for percpu array inner map replacement |
|  | CVE-2026-145929 | `a6b49d27c179` | mainline | KVM: arm64: Validate the offset to the mem access descriptor |
|  | CVE-2026-80544 | `0864a163783b` | mainline | s390/zcrypt: Improve EP11 CPRB domain handling with ASN.1 parsing |
|  | CVE-2026-80545 | `17ac0bc866fc` | mainline | s390/zcrypt: Improve EP11 CPRB length and overflow checks |
|  | CVE-2026-80546 | `35ac6754ba6d` | mainline | s390/zcrypt: Improve CCA CPRB length and overflow checks |
|  | CVE-2026-80543 | `eb3632544724` | mainline | s390/zcrypt: Pad trailing CCA or EP11 message with zeros |
|  | CVE-2026-90306 | `8ed9bff906cf` | mainline | ARM: 9481/2: breakpoint: CFI breakpoints only on demand |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-139055 | `242757d109bd` | mainline | ARM: imx: Fix suspend/resume crash with Clang CFI |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98824 | `6bdcdb31318c` | mainline | wifi: mac80211: validate TX status rate metadata |
|  | CVE-2026-98740 | `b62a264163ca` | mainline | EDAC/altera: Drop __init from ECC setup paths for re-probe safety |
|  | CVE-2026-98932 | `eef3b67f9c67` | mainline | EDAC/altera: Fix use-after-free in error paths |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-98966 | `184b5ddf82d4` | mainline | bonding: fix the program leak when XDP is replaced |
|  | CVE-2026-157698 | `18e03721933c` | mainline | netfilter: disable br_netfilter in user namespaces |
|  | CVE-2026-161666 | `45e28b01e4d0` | mainline | Bluetooth: hci_qca: Don't use the serdev port after a failed reopen |
|  | CVE-2026-161665 | `ee43bade37c4` | mainline | Bluetooth: hci_serdev: serialize flush with transmit work |
|  | CVE-2026-161729 | `90224f13bdc7` | mainline | bpf: Don't use an unset inner transport header |
|  | CVE-2026-46279 | `6b1842775a46` | stable-list | mm/alloc_tag: clear codetag for pages allocated before |
|  | CVE-2026-52953 | `a6dea58d8625` | stable-list | iommu/vt-d: Fix oops due to out of scope access |
|  | CVE-2026-52960 | `544576f0f05c` | mainline | ceph: put folios not suitable for writeback |
|  | CVE-2026-99472 | `da260bcb56fe` | stable-list | KVM: pfncache: use a dedicated invalidation sequence for cache refresh |
|  | CVE-2025-40025 | `c18ecd99e0c7` | claude | f2fs: fix to do sanity check on node footer for non inode dnode |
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
|  | CVE-2026-93099 | `2566b5cd6a27` | claude | fs/resctrl: Fix UAF from worker threads when domains are removed |
|  | CVE-2026-98926 | `8fa813b7fd1e` | claude | drm/amd/display: Remove sink usage from DPMS |
|  | CVE-2026-98815 | `—` | claude | nvme: add nvme_get_ns_head() |
|  | CVE-2026-98815 | `9952f3882ecb` | claude | nvme: fix cdev lifetime |
|  | CVE-2026-93047 | `fa98563ab00d` | claude | drm/v3d: Associate BOs with every job that accesses them |
|  | CVE-2026-92518 | `52fb1756ea1d` | claude | riscv, bpf: Fix kernel stack corruption in tailcall with CFI |
|  | CVE-2026-74560 | `a3c8382ebce4` | claude | xsk: fix buffer leak in xsk_drop_skb() for AF_XDP multi-buffer Tx |
|  | CVE-2026-90379 | `915672c5ae32` | claude | wifi: mt76: mt7921: Add PCIe AER handler support to prevent system crash |
|  | CVE-2026-93276 | `49c9b71b4508` | claude | phy: renesas: phy-rcar-gen3-usb2: Fix devm action registration for disabled VBUS regulator |
|  | CVE-2026-90261 | `ecc05eda9a34` | claude | btrfs: zoned: flush active metadata block group at btree_writepages() start |
|  | CVE-2026-90317 | `180c7000712d` | claude | bpf: Invalidate RCU pointers after final spin unlock |
|  | CVE-2026-90315 | `747b9bbbbdfd` | claude | PCI/sysfs: Add lockdown checks to legacy I/O and memory handlers |
|  | CVE-2026-98087 | `dae5c0292080` | claude | sched/rt,dl: Skip migrate-disabled tasks when picking a push candidate |
|  | CVE-2026-98341 | `dab68a74e90b` | claude | wifi: cfg80211: don't free driver-owned scan requests |
|  | CVE-2026-98338 | `708f9d43d6a2` | claude | wifi: cfg80211: ibss: ref BSS entry for joined event |
|  | CVE-2026-98333 | `78183e833195` | claude | wifi: mac80211: reset the LED state when ifup fails |
|  | CVE-2026-98313 | `e249a6e2a130` | claude | drm/msm/dp: skip PUSH_IDLE when the link was never enabled |
|  | CVE-2026-98294 | `4e93c65f8782` | claude | Bluetooth: hci_qca: Do not write to the serial port after it is closed |
|  | CVE-2026-98286 | `c391a40f7188` | claude | drop_monitor: use timer_shutdown_sync() to prevent timer rearming during teardown |
|  | CVE-2026-98279 | `76bf149cd029` | claude | btrfs: handle lack of space when cleaning up verity items |
|  | CVE-2026-98277 | `490599ab2313` | claude | eth: fbnic: ring the doorbell if a burst ends in a drop |
|  | CVE-2026-98273 | `a5f7a5bb3b7f` | claude | x86/kprobes: Fix crash when probing CS CALL instructions |
|  | CVE-2026-98628 | `261b61d3735b` | claude | bpf: Make post-verification instruction rewrites killable |
|  | CVE-2026-98599 | `79a9172f3ab4` | claude | bpf: Reject non-negative offsets in stack_slot_obj_get_spi() |
|  | CVE-2026-98589 | `a6c1edfbe240` | claude | bpf: Reject pkt arguments in mutating subprogs |
|  | CVE-2026-98747 | `499485a67fba` | claude | serial: core: fix NULL pointer dereference in serial_core_unregister_port() |
|  | CVE-2026-98929 | `c2de369c5c5b` | claude | macsec: initialize SecY before registering the netdevice |
|  | CVE-2026-98558 | `06e3f54e8b22` | claude | net: flush skb_defer_nodes in dev_cpu_dead() |
|  | CVE-2026-98556 | `296c83b5ccc8` | claude | gve: DQO: reject TSO packets with an out of range MSS |
|  | CVE-2026-98816 | `ad139384ecdd` | claude | bpf: Fix overflow of jump offset in constant blinding |
|  | CVE-2026-98471 | `93de2a6a4b91` | claude | KVM: SEV: Do cache maintenance on the source VM during intra-host migration |
|  | CVE-2026-98795 | `0d2c49915bc3` | claude | net: sparx5: skip ptp deinit if init was skipped |
|  | CVE-2026-98972 | `e06b678e3b4e` | claude | cgroup/cpuset: Don't access cpuset_cgrp_subsys.root in is_in_v2_mode() |
|  | CVE-2026-98789 | `fbd97dd1d3ce` | claude | bpf: Fix objects stuck in free_by_rcu_ttrace |
|  | CVE-2026-98999 | `cf238c067eaa` | claude | drm/xe: Fix stale pinned_link entry when fb-pin performs the final unpin |
|  | CVE-2026-98958 | `752770d7a58c` | claude | wifi: mt76: account non-AQL frames per peer rather than per link |
|  | CVE-2026-98954 | `44378d02c5aa` | claude | net: always dissect GSO packets in __virtio_net_hdr_to_skb() |
|  | CVE-2026-98951 | `59052a88ba5f` | claude | riscv: ptrace: Zero-initialize regset buffers before copyin |
|  | CVE-2026-99209 | `448e76cbdc66` | claude | drm/xe: skip eviction of a BO with no resource |
|  | CVE-2026-99189 | `38d44f78f041` | claude | gpio: mxc: fix race between chained IRQ handler install and probe completion |
|  | CVE-2026-99151 | `55a67aa89342` | claude | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions |
|  | CVE-2026-98718 | `973ea70393e8` | claude | KVM: SEV: Do cache maintenance on the source VM *before* clearing SEV state |
|  | CVE-2026-98420 | `d7fd1f98607f` | claude | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-98115 | `d12168084c8c` | claude | ksmbd: safely drain sessions during logoff |
|  | CVE-2026-98115 | `636abbe7a66d` | claude | ksmbd: fix sparc build with atomic work state |
|  | CVE-2026-43188 | `707104682e3c` | claude | ceph: do not propagate page array emplacement errors as batch errors |
|  | CVE-2026-53107 | `a57f35fc19ad` | claude | wifi: libertas: use USB anchors for tracking in-flight URBs |
|  | CVE-2026-53107 | `7c5c2b661bdb` | claude | wifi: libertas: don't kill URBs in interrupt context |
|  | CVE-2026-72345 | `0f0e4ae6975c` | claude | net/mlx5: LAG, Fix off-by-one in single-FDB error rollback |
|  | CVE-2026-98431 | `a44a3f175eae` | claude | RDMA/uverbs: Fix mmap_lock/disassociation_lock circular dependency |
|  | CVE-2026-99664 | `79cb51d538ab` | claude | mm/gup: recheck the PUD under PTL in follow_pud_mask() |
|  | CVE-2026-99369 | `bbfa823f624d` | claude | NFSD: Destroy a recalled delegation the client does not hold |
|  | CVE-2026-98304 | `23ca4ddc4fce` | claude | net: bcmgenet: restore the hardware filters on open |
|  | CVE-2026-92493 | `8d31bb145164` | claude | cpufreq: amd-pstate-ut: Skip tests when amd-pstate driver is not active |
|  | CVE-2026-98799 | `17637e1a581a` | claude | bpf: Skip detached progs in trampoline images that are still in use |
|  | CVE-2026-99215 | `5b4bd13e0552` | claude | power: supply: core: prevent unregistering a power supply while a callback runs |
|  | CVE-2026-99493 | `7b88e8b6d714` | claude | s390/zcrypt: Guard domain index uses against speculative bypass |
|  | CVE-2026-99652 | `d03df42ddae1` | claude | mm: fix deadlock of mremap() against UFFDIO_MOVE |
|  | CVE-2026-90040 | `309d28576f0a` | claude | KVM: SVM: Fix SNP AP destroy race with VMRUN |
|  | CVE-2026-90040 | `d1a3c2162334` | claude | KVM: SEV: Forcefully invalidate SNP VMSA if its backing gmem page is zapped |
|  | CVE-2026-100085 | `8276a44f0a0b` | claude | serial: 8250_omap: set priv->line before enabling the IRQ |
|  | CVE-2026-138922 | `780cd10c8e78` | claude | crypto: sa2ul - Fix HMAC key preparation |
|  | CVE-2026-139080 | `415ad9147484` | claude | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-139085 | `79ff49a72c06` | claude | Bluetooth: L2CAP: fix race condition in l2cap_sock_shutdown() |
|  | CVE-2026-139321 | `c6dc0a288d4e` | claude | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-143261 | `309f7a5585ae` | claude | libfs: walk offset directories in offset order |
|  | CVE-2026-99934 | `085bb18a0b91` | claude | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-139706 | `4cf50332b538` | claude | crypto: rsassa-pkcs1 - reject undersized keys when signing |
|  | CVE-2026-99906 | `68c11eed4f80` | claude | KVM: arm64: Sanitise ID_AA64MMFR3_EL1.S1P[IO]E |
|  | CVE-2026-100053 | `c8b349f9daf6` | claude | ublk: let STOP_DEV cancel the server's commands before its release |
|  | CVE-2026-139079 | `33154da9f780` | claude | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-139082 | `32d86e048d8e` | claude | Bluetooth: L2CAP: hold conn->lock for __l2cap_ecred_conn_rsp_defer |
|  | CVE-2026-139104 | `db2c610df81e` | claude | eth: bnxt: recycle agg buffers when Rx head buffer allocation fails |
|  | CVE-2026-139138 | `d5d859a6efff` | claude | ice: use reference counting and SRCU for PTP port access |
|  | CVE-2026-139165 | `a43e0718a4ab` | claude | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | claude | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-143060 | `20bed0d6ff62` | claude | ksmbd: evaluate the DACL in order for explicit access requests |
|  | CVE-2026-99860 | `6fb4e32f2ce3` | claude | inet: frags: prevent acceptance of partially authenticated reassembly |
|  | CVE-2026-99975 | `10463bcd4349` | claude | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-139193 | `69a75e4f3776` | claude | cgroup/cpuset: Properly compute effective xcpus in update_parent_effective_cpumask() |
|  | CVE-2026-139296 | `f693030a187b` | claude | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-139299 | `5bdd61e98da5` | claude | bpf: Free what map_free() unlinks for sleepable readers |
|  | CVE-2026-139304 | `3e6d7522af2c` | claude | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-80670 | `5484b43a0ec8` | claude | perf tools: Use perf_env__get_cpu_topology() in machine__resolve() |
|  | CVE-2026-139310 | `070a96b2a98f` | claude | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-98924 | `3bc4e4410830` | claude | vfs: Remove unnecessary list_for_each_entry_safe() from evict_inodes() |
|  | CVE-2026-98924 | `7459c0218742` | claude | fs: avoid repeated scans in evict_inodes() |
|  | CVE-2026-139452 | `f3607b6952ca` | claude | ALSA: hda: Stop unsol events and jack polling before codec unbind |
|  | CVE-2026-139452 | `7a78c18bffc6` | claude | ALSA: hda: Disable unsol event handling at error and shutdown paths |
|  | CVE-2026-139452 | `66530fbe5252` | claude | ALSA: hda: Stop unsol event and jack polling at hda-ext device removal, too |
|  | CVE-2026-139454 | `bcda00c78d07` | claude | cxl/port: Attach endpoints to a dport under the lock that pins it |
|  | CVE-2026-139455 | `b72a03ebd958` | claude | cxl/core: Hold the dport host lock across dport lookup and use |
|  | CVE-2026-139555 | `98421ba5925f` | claude | soundwire: debugfs: replace writable string helper |
|  | CVE-2026-139565 | `f1c3b87896e6` | claude | ice: size ring stats arrays from the final queue count |
|  | CVE-2026-139738 | `4de5a8a0eddd` | claude | wifi: ath12k: fix DMA unwind for ext MSDU descriptor retry |
|  | CVE-2026-142815 | `0977715850ac` | claude | smb/server: introduce struct ksmbd_transport_write |
|  | CVE-2026-142815 | `49f6a485868e` | claude | smb/server: use MSG_EOR for async interim response |
|  | CVE-2026-142815 | `c0632d2010ff` | claude | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142815 | `146c3fc6540e` | claude | ksmbd: keep retry timeout clamp bounds constant |
|  | CVE-2026-142930 | `6c40719489c8` | claude | wifi: ath12k: fix stale skb pointers after aligned TX payload shift |
|  | CVE-2026-143233 | `94ae1259175f` | claude | xsk: fix list corruption in xsk_buff_add_frag() |
|  | CVE-2026-143279 | `e6f50e602e37` | claude | cpufreq: Hold the policy write lock when changing boost state |
|  | CVE-2026-142814 | `14ad1f21fbf0` | claude | ksmbd: retry break notifications on another connection |
|  | CVE-2026-143574 | `5367e14e92bb` | claude | ipvs: wait grace period before reusing destinations |
|  | CVE-2026-143655 | `566ed98e48be` | claude | drm/amdgpu: fix TLB invalidation fence handling v4 |
|  | CVE-2026-139566 | `66444f06a9fe` | claude | ice: rebuild ring stats arrays instead of reallocating them in place |
|  | CVE-2026-145909 | `9bd8ee0c1614` | claude | smb: client: don't replay handle reopens inside SMB2_open() |
|  | CVE-2026-146023 | `5584a17feee0` | claude | ipv6: do not wait for a running gc in ip6_dst_gc() |
|  | CVE-2026-146248 | `30a4416d49b0` | claude | drm/i915/gem: Count mapped pages in a folio |
|  | CVE-2026-146382 | `ae66bd41b86f` | claude | power: supply: core: fix use-after-free of supplier names |
|  | CVE-2026-156716 | `16e83007cdc8` | claude | cgroup/freezer: Add cgroup CGRP_FROZEN flag update helper |
|  | CVE-2026-156716 | `4e381a1ef59e` | claude | cgroup/freezer: check own tasks and descendants for the frozen state |
|  | CVE-2026-156724 | `e7d2f93a4426` | claude | phy: rockchip: inno-hdmi: Fix potential stale clock provider |
|  | CVE-2026-146116 | `fee0b300b693` | claude | xfrm: Serialize device state teardown |
|  | CVE-2026-146115 | `d4a171f1bcd6` | mainline | xfrm: Wait for an RCU grace period before freeing device state |
|  | CVE-2026-138833 | `d350956d829f` | claude | proc/task_mmu: handle special PMDs in clear_refs and pagemap |
|  | CVE-2026-138944 | `393cf700e624` | claude | dma-mapping: Provide an interface to allow allocate IOVA |
|  | CVE-2026-138944 | `953439251b59` | claude | media: venus: Fix iova allocation from restrict region |
|  | CVE-2026-139192 | `d3873b45bea4` | claude | cgroup/cpuset: Fix incorrect effective_cpus bug in update_cpumasks_hier() |
|  | CVE-2026-139226 | `228e21764b38` | claude | Drivers: hv: Run VMBus kexec cleanup from syscore shutdown |
|  | CVE-2026-98444 | `ffb48dccce19` | claude | xfs: drop dquot flush lock when we can't find a buffer to flush |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-64160 | `8cf8b5ae8e09` | claude | cifs: Fix undefined variables |
|  | CVE-2026-64160 | `117b8bbd2b80` | claude | netfs: Document the remote size member and its accessors |
|  | CVE-2026-98125 | `01261a6fa48b` | claude | smb/client: fix stale page cache in insert/collapse range |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
|  | CVE-2026-143299 | `e498eb93f961` | claude | virtio_ring: use shadow flags when detaching split descriptors |
|  | CVE-2026-143299 | `03f05c4eeb7b` | claude | virtio_ring: determine descriptor flags at one time |
|  | CVE-2026-99792 | `31b9028c77dc` | claude | ksmbd: convert tree_conns_lock to rw_semaphore |
|  | CVE-2026-99792 | `2ff3730998b0` | claude | smb/server: prevent file publication after tree disconnect |

### Needs a backport (53)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157806 | `d4f750317ec2` | stable-queue | i2c: muxes: pca954x: free parent IRQ before dismantling IRQ domain |
|  | CVE-2026-157431 | `e0696bf65006` | stable-queue | scsi: rpmb: core: Guard frame requests and teardown with mutex |
| does not build | CVE-2026-161611 | `3b82a2c42318` | stable-queue | Drivers: hv: vmbus: copy dynamic IDs before dropping the lock |
|  | CVE-2026-157733 | `fd2bb2e50a06` | stable-queue | kernfs: don't take a failed id allocation for a wrap |
|  | CVE-2026-157728 | `db29e94eb113` | stable-queue | tracing: Fix double free of event probe data on registration failure |
|  | CVE-2026-157716 | `7c7f57e5376f` | stable-queue | tun: clamp zero-copy copylen to remaining payload length |
|  | CVE-2026-157651 | `ba743a69106a` | stable-queue | net/mlx5e: Fix channel stall after NAPI moves to another CPU |
|  | CVE-2026-157797 | `a153469511b7` | stable-queue | mptcp: do not fallback while old data is in flight |
|  | CVE-2026-157699 | `603d50c9660e` | stable-queue | i2c: imx: unmap the DMA buffer when a transfer is terminated |
|  | CVE-2026-157799 | `7655122a008a` | stable-queue | mptcp: drop non-MP_JOIN cookie ACKs on PM listeners |
|  | CVE-2025-38311 | `120f28a6f314` | mainline | iavf: get rid of the crit lock |
|  | CVE-2025-40146 | `b86433721f46` | mainline | blk-mq: fix potential deadlock while nr_requests grown |
|  | CVE-2025-71315 | `02e2681ffe1a` | mainline | drm/vkms: Convert to DRM's vblank timer |
|  | CVE-2026-43115 | `a6fc88b22bc8` | mainline | srcu: Use irq_work to start GP in tiny SRCU |
|  | CVE-2026-43029 | `5dd8025a49c2` | mainline | mptcp: fix soft lockup in mptcp_recvmsg() |
|  | CVE-2026-74337 | `89edbdfc5d03` | mainline | bpf: Fix NMI/tracepoint re-entry deadlock on lru locks |
|  | CVE-2026-80899 | `c37460cd9b2f` | mainline | erofs: remove fscache backend entirely |
|  | CVE-2026-90401 | `3fe5b7c9fb72` | mainline | md: remove REQ_NOWAIT support from raid1/10/456 |
|  | CVE-2026-157691 | `355323a4dc94` | mainline | KVM: x86/mmu: Reload MMU on *every* page pre-fault attempt/iteration |
|  | CVE-2026-161743 | `06e0d3b89da1` | mainline | kprobes: Make optprobe optimizer multi-generational and asynchronous |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-139204 | `d09c2aa3109f` | mainline | bpf: Track borrowed iterator results by default |
|  | CVE-2026-99873 | `1233dd17f99c` | mainline | drm/amdkfd: tear down KFD processes before early fini_sw on disconnect |
|  | CVE-2026-161623 | `23d96de472f7` | mainline | net: stmmac: re-apply taprio offload in __stmmac_open() and stmmac_resume() |
|  | CVE-2026-161622 | `1eebde8ecede` | mainline | Bluetooth: hci_core: Convert hci_conn flags to a bitmap |
|  | CVE-2026-143220 | `908561cc4b4d` | mainline | net/mlx5: Use only loaded devices for PTP clock operations |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-143038 | `fb39fbd782bc` | mainline | smb: client: retry writeback on interrupts and allocation failures |
|  | CVE-2026-145989 | `59d223256f59` | mainline | smb: client: retry writeback after losing the connection, share or handle |
|  | CVE-2026-161687 | `f8ea398448ce` | mainline | smb: client: let umount -f stop waiting for reconnects on hard mounts |
|  | CVE-2026-145970 | `1eaa31fa4112` | mainline | x86/rust: use `-Zindirect-branch-cs-prefix` for RETPOLINE builds |
|  | CVE-2026-157509 | `4fec59cdc2f3` | mainline | sched_ext: Don't allow unlocked kfuncs from ops.dump() and ops.init_cids() |
|  | CVE-2026-157821 | `367972113065` | mainline | misc: fastrpc: fix init ordering race in rpmsg probe |
|  | CVE-2026-161713 | `44926897b6c2` | mainline | mm/vma: drop mm asynchronously in vma_start_read() |
|  | CVE-2026-157817 | `19b83abcff62` | mainline | virtiofs: fix forget leak on submount unmount |
|  | CVE-2026-157766 | `f888858a9b6a` | mainline | KVM: arm64: nv: Fix AT emulation for TCR2_EL1 |
|  | CVE-2026-146267 | `3258f5edc094` | mainline | smb: smbdirect: introduce smbdirect_connection_invalidate_rkey() and its logic |
|  | CVE-2026-161608 | `dd909128b1cd` | mainline | fsverity: Hold inode lock while building the Merkle tree |
|  | CVE-2026-146244 | `49bb2f84fec0` | mainline | kprobes: Cool optprobe when dequeuing from optimizing_list |
|  | CVE-2026-161616 | `60d7b31ffca3` | mainline | kprobes: Fix reuse_unused_kprobe() and unoptimization when disarmed |
|  | CVE-2026-157740 | `8bf94d7d3979` | mainline | intel: Copy the exact length of XSk packets to skbs |
|  | CVE-2026-157795 | `2bf5f1f400fa` | mainline | mptcp: don't resend data acked without MPTCP opts |
|  | CVE-2026-157796 | `95c616c962fb` | mainline | mptcp: stop resending data to a peer that fell back |
|  | CVE-2026-157734 | `2204ee09145a` | mainline | kernfs: RCU free a new node that was already in the idr |
|  | CVE-2026-157732 | `3bbf289036b5` | mainline | fs/ntfs3: fix double ni_unlock() in ntfs_readdir() |
|  | CVE-2026-157711 | `8495ec1e29dd` | mainline | bnxt_en: Restart queues without unused AGG rings |
|  | CVE-2026-157707 | `484e57d2728c` | mainline | tcp: fix divide by zero in tcp_rcvbuf_grow() |
|  | CVE-2026-74354 | `80b89d0226a0` | mainline | bpf: Take mmap_lock in zap_pages() |
|  | CVE-2026-74314 | `a3a81d247651` | mainline | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-68382 | `9b7e60184f4b` | mainline | drm/xe/guc: Hold device ref until queue teardown completes |
|  | CVE-2026-98288 | `15989abd74f1` | mainline | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-98803 | `88095728511e` | mainline | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-146252 | `62fd917f6d2d` | mainline | Bluetooth: hci_serdev: stop write_work before closing the port |

### Needs a backport, low priority (no Armbian config builds the code) (19)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157384 | `389ce3e5088d` | stable-queue | drm/amdkfd: fix use-after-free in create_process() error path |
|  | CVE-2026-157715 | `c4d02c5edb12` | stable-queue | net: bgmac: fix RX frame length check |
|  | CVE-2026-161613 | `1624c4127d3a` | stable-queue | s390/zcrypt: Put the opened zcdn device in zcrypt_release() |
|  | CVE-2026-93216 | `90f095b816e2` | mainline | mm/page_owner: use memcg_data snapshot to avoid TOCTOU in print_page_owner_memcg() |
| does not build | CVE-2026-90098 | `b62793a7baee` | mainline | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-139550 | `d261a371e3b7` | mainline | fbnic: Rework the BMC state pulled from the capabilities message |
|  | CVE-2026-139403 | `e1d2d60b1f50` | mainline | hisi_acc_vfio_pci: fix NULL dereference in reset_prepare on PF passthrough |
|  | CVE-2026-139402 | `a80597900b8a` | mainline | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-99447 | `0b591332a2bd` | mainline | spi: spi-pci1xxxx: quiesce DMA engines on transfer timeout |
|  | CVE-2026-139239 | `95811c873d1b` | mainline | ibmveth: do not close twice after a failed reopen |
|  | CVE-2026-142898 | `c9b95adc755f` | mainline | ibmveth: step past bad RX correlators instead of spinning or oopsing |
|  | CVE-2026-139237 | `fd052c6823b3` | mainline | ibmveth: release the pool kobjects when probe fails |
|  | CVE-2026-139235 | `9486c89a8e15` | mainline | ibmveth: check headers in the RX large send and checksum helpers |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-161600 | `2d03acea61cb` | mainline | idpf: keep the mailbox up while tearing down vports on shutdown |
|  | CVE-2026-157777 | `e8a4c8ce53b5` | mainline | drm/amdkfd: reject KFD fd inherited across execve |
|  | CVE-2026-157782 | `5b788a0410e5` | mainline | drm/amd/display: Bound the DMCUB tracebuffer debugfs by its window |
|  | CVE-2026-157704 | `ddb375d2ea5f` | mainline | drm/xe/guc: Restore TDR timeout when resubmitting jobs after GT reset |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | mainline | drm/vc4: Disable the V3D interrupt across runtime suspend |

### cve/ backport does not apply on this base (23)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-74354 | `80b89d0226a0` | claude | bpf: Take mmap_lock in zap_pages() |
|  | CVE-2026-74314 | `a3a81d247651` | claude | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-68382 | `—` | claude | drm/xe/migrate: Switch from drm to dev managed actions |
|  | CVE-2026-68382 | `9b7e60184f4b` | claude | drm/xe/guc: Hold device ref until queue teardown completes |
|  | CVE-2026-98180 | `01c8d1f385f7` | claude | drm/msm: RCU-free the scheduler-containing ring and VM objects |
|  | CVE-2026-98180 | `ecec875a6c33` | claude | dma-fence: Add helpers for accessing driver and timeline name |
|  | CVE-2026-98180 | `68ff0e07f9b3` | claude | sync_file: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `5cc809d62b8c` | claude | drm/i915: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `ad10976d6cf0` | claude | sync_file: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `4d2f8bc628ce` | claude | drm/i915: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `506aa8b02a8d` | claude | dma-fence: Add safe access helpers and document the rules |
|  | CVE-2026-98180 | `033559473dd3` | claude | dma-fence: Fix safe access wrapper to call timeline name |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |
|  | CVE-2026-98803 | `88095728511e` | claude | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-98946 | `—` | claude | drm/vc4: Use devm_request_irq() for automatic cleanup |
|  | CVE-2026-98946 | `6abc8e4dcfbc` | claude | drm/vc4: Disable the V3D interrupt across runtime suspend |
|  | CVE-2026-90237 | `6031487d4e27` | claude | netfilter: nf_conntrack_helper: dynamically allocate struct nf_conntrack_helper |
|  | CVE-2026-90237 | `fe97fd540a03` | claude | netfilter: nf_conntrack_pptp: move GRE specific cleanup to GRE tracker |
|  | CVE-2026-90237 | `ac46f3f35b6e` | claude | netfilter: nf_conntrack_helper: add refcounting from datapath |
|  | CVE-2026-90237 | `3679da4ad8be` | claude | netfilter: nft_ct: move custom expectation support to helper |
|  | CVE-2026-90129 | `—` | claude | virtio_balloon: factor out virtballoon_quiesce() |
|  | CVE-2026-90129 | `7e17eef04600` | claude | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-146252 | `62fd917f6d2d` | claude | Bluetooth: hci_serdev: stop write_work before closing the port |

### Not affected per work package (needs review) (4)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-72210 | `18760a74ef7c` | mainline | ntfs: fix off-by-one in mapping pairs decoding bounds checks |
|  | CVE-2026-139636 | `48c72318ef1e` | mainline | HID: Intel-thc-hid: Intel-quicki2c: Use hid_safe_input_report() |
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |
|  | CVE-2026-139270 | `db27a748a399` | mainline | cgroup/cpuset: Properly disabling partition when partition state switching fails |

### Not affected (reviewed) (75)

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
|  | CVE-2026-68086 | `044925f9b565` | mainline | mm: fs: remove filemap_nr_thps*() functions and their users — fix already in 6.12.y as 9108ee3d5f70 |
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
|  | CVE-2026-142928 | `364e520095b2` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when verifying — crypto/rsassa-pkcs1.c (sig_alg backend, 1e562deacecc) is not in 6.12; rsa-pkcs1pad.c allocates key_size + digest_size with digest_size >= 1, so the leading-zero advance stays in the buffer |
|  | CVE-2026-98296 | `4b837ebd0ea2` | mainline | Bluetooth: btintel_pcie: validate TX skb length in send_sync — stable 3d6ba6be9bef already checks the length in the only caller |
|  | CVE-2026-142947 | `b25af6afd2f2` | mainline | cxl/core: Skip einj_inject creation when devm_add_action_or_reset() fails — fix wraps the devm_add_action_or_reset(..., remove_debugfs, ...) line added by 9185b1a3043c; cxl_debugfs_create_dport_dir() in 6.12 has no such line |
|  | CVE-2026-98616 | `4bcc4a92c603` | mainline | eth: fbnic: reset num_napi when the napi vectors are freed — 6.12 fbnic uses a napi list; no fbnic_dbg_down() |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment — BRBE driver (drivers/perf/arm_brbe.c) not in 6.12 |
|  | CVE-2026-98939 | `e3ee38c1bc0b` | mainline | x86/mm: Drop unnecessary PMD page copy when freeing — d5d8b8662e6e absent; change_page_attr_set_clr() takes no init_mm lock |
|  | CVE-2026-98719 | `8abbc76120a7` | mainline | KVM: SEV: Nullify "have run CPUs" mask pointer when freeing it — have_run_cpus not in 6.12 |
|  | CVE-2026-98843 | `8db55c5cd831` | mainline | netfs: zero gaps in read-gaps folio to avoid writing back stale data — 6.12 read collector zeroes short-read tails (netfs_clear_unread()) |
|  | CVE-2026-98839 | `39495ef5d6f8` | mainline | vt: selection: Fix unsigned underflow and slab-out-of-bounds read in paste_selection() — 6.12 checks buf_len > pasted under the lock in the loop |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — active ns refs (3a18f809184b) not in 6.12; put_nsproxy() only drops refs the new nsproxy owns |
|  | CVE-2026-145952 | `dbde656f2f7a` | mainline | NFSv4/flexfiles: Hold a device node reference for layoutstats encoding — mirror_ds is set once (cmpxchg from NULL) and put only in ff_layout_free_mirror(); the layoutstats mirror ref pins it; the CHANGE re-point (d599d14a2d73) is not in this series |
|  | CVE-2026-99093 | `2fb552b0bee7` | mainline | mm: don't schedule deferred kernel page table freeing while booting — no deferred kernel page-table freeing (pagetable_free_kernel()) in 6.12 |
|  | CVE-2026-100007 | `5d0e57ea8e37` | mainline | ntfs: persist the dirty state after the final put_super() commits — the fix is in fs/ntfs, the classic NTFS driver, which 6.12 does not have: 6.12 has only fs/ntfs3, and CONFIG_NTFS_FS is an alias that selects NTFS3_FS |
|  | CVE-2026-146061 | `3f5836568741` | mainline | ntfs: bound the adjacent cluster in MFT bitmap extension — fs/ntfs (classic) not in 6.12; removed upstream and back only with 1e9ea7e04472 |
|  | CVE-2026-146155 | `8506a8031ebf` | mainline | ntfs: validate and reserve bad clusters at mount — fs/ntfs (classic) not in 6.12; removed upstream and back only with 1e9ea7e04472 |
|  | CVE-2026-143085 | `9ce6fca02867` | mainline | sched_ext: Fix stale pick when the donor changes during dispatch — 6.12 has no proxy execution: SCHED_PROXY_EXEC does not exist and rq->donor is an alias of rq->curr, so the donor cannot change during dispatch |
|  | CVE-2026-157687 | `689dfffc33af` | mainline | arm64: dts: qcom: agatti: Make the ADSP remote heap no-map — qcm2290.dtsi in 6.12 has no adsp-rpc-remote-heap node; the other remote heap nodes are already no-map |
|  | CVE-2026-143400 | `29dfa436bc48` | mainline | virtio_net: check RX buffer length before DMA sync — rq->do_dma in virtio_net is never set in 6.12 (virtqueue_set_dma_premapped() has no caller in drivers/net); the sync with the device length is only behind do_dma |
|  | CVE-2026-157404 | `b7ec917b515d` | mainline | gpio: cdev: fix memory leak in lineinfo_changed_notify — fix frees ctx on the lineinfo_changed_notify() error path; 6.12 has no ctx (40b7c49950bd and d4cd0902c156 not in 6.12) and returns NOTIFY_DONE with chg on the stack |

### Not affected per CVE record (stable queued the fix) (2)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
| does not build | CVE-2026-139084 | `a69dd52612ea` | stable-queue | Bluetooth: 6lowpan: use l2cap_chan_close_unlocked() |
|  | CVE-2026-139083 | `df5175dfcf48` | stable-queue | Bluetooth: 6lowpan: avoid concurrent peer_del() in bt_6lowpan_disconnect |

### cve/ backport of a fix stable dropped from this series (9)

| CVE | Upstream | Backport | Dropped from the stable queue |
|---|---|---|---|
| CVE-2026-31777 | `277c6960d4dd` | cve/CVE-2026-31777/6.12 | 2026-10-18T15:17:50Z alsa-ctxfi-check-the-error-for-index-mapping.patch (stable-queue b3dc4748bda1) |
| CVE-2026-89722 | `dc76258d0132` | cve/CVE-2026-89722/6.12 | 2026-09-04T14:11:13Z pci-sysfs-fix-out-of-bounds-read-in-pci_write_legacy_io.patch (stable-queue b2feebaf73df) |
| CVE-2026-92518 | `52fb1756ea1d` | cve/CVE-2026-92518/6.12 | 2026-10-18T15:17:50Z riscv-bpf-fix-kernel-stack-corruption-in-tailcall-wi.patch (stable-queue b3dc4748bda1) |
| CVE-2026-98929 | `c2de369c5c5b` | cve/CVE-2026-98929/6.12 | 2026-10-01T11:28:10Z macsec-initialize-secy-before-registering-the-netdev.patch (stable-queue 11c18f4809bf) |
| CVE-2026-98471 | `93de2a6a4b91` | cve/CVE-2026-98471/6.12 | 2026-10-01T11:28:10Z kvm-sev-do-cache-maintenance-on-the-source-vm-during-intra-host-migration.patch (stable-queue 11c18f4809bf) |
| CVE-2026-99215 | `5b4bd13e0552` | cve/CVE-2026-99215/6.12 | 2026-11-18T12:34:54Z power-supply-core-prevent-unregistering-a-power-supp.patch (stable-queue 103f1022449e) |
| CVE-2026-80670 | `5484b43a0ec8` | cve/CVE-2026-80670/6.12 | 2026-10-19T16:33:41Z perf-tools-use-perf_env__get_cpu_topology-in-machine.patch (stable-queue 51d3b71c66d0) |
| CVE-2026-98444 | `ffb48dccce19` | cve/CVE-2026-98444/6.12 | 2026-10-02T06:26:39Z xfs-drop-dquot-flush-lock-when-we-can-t-find-a-buffer-to-flush.patch (stable-queue 009e359596e1) |
| CVE-2026-143299 | `e498eb93f961` | cve/CVE-2026-143299/6.12 | 2026-12-11T10:48:54Z virtio_ring-use-shadow-flags-when-detaching-split-de.patch (stable-queue 5adf12246e1c) |

The backport stays in the set. Read the reason in the stable-queue commit and check that the backport does not bring the same problem.

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 6.1 (base 6.1.197, `711867e49b17`)

Already in tree: 92 · Other architectures (not built): 27 · cve/ backports no longer needed: 10

### Included (693)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-143604 | `9191c2c1a76a` | stable-queue | fuse: fix possible UAF in fuse_direntplus_link() |
|  | CVE-2026-146354 | `47d15cbc6b0d` | stable-queue | Input: raydium_i2c_ts - validate report parameters |
|  | CVE-2026-157504 | `8eb922c5c467` | stable-queue | ext4: record writeback error when discarding pages on failed delalloc |
|  | CVE-2026-157515 | `d5fd7d0564d8` | stable-queue | ext4: fix extent status cache clearing when truncating inline data |
|  | CVE-2026-157427 | `5024fac61bb1` | stable-queue | scsi: target: core: Reject emulated data-in commands with a data-out buffer |
|  | CVE-2026-157495 | `2cfcd9fa8734` | stable-queue | ext4: return an error when a journal block is not mapped |
|  | CVE-2026-157506 | `79906e00636e` | stable-queue | ext4: don't cache unzeroed blocks as written after a failed zeroout |
|  | CVE-2026-157378 | `5935007cb104` | stable-queue | drm/amdkfd: invalidate destroyed events and track all active waiters |
|  | CVE-2026-157489 | `263f338d312a` | stable-queue | ext4: fix WARNING in ext4_journalled_invalidate_folio |
|  | CVE-2026-146247 | `52424a7805a0` | stable-queue | thermal: sysfs: take the zone lock in the tzp attribute handlers |
|  | CVE-2026-146243 | `cd045136b894` | stable-queue | lsm: don't call d_path() when current->fs is NULL |
|  | CVE-2026-146386 | `a559f93c5719` | stable-queue | tracing: Sync and disable fsnotify_work before removing trace instance |
|  | CVE-2026-157480 | `b704f052aa94` | stable-queue | sched/core: Clear a stale rq->core_pick after dequeue |
|  | CVE-2026-157465 | `b9fe7a5d3164` | stable-queue | ipv6: icmpv6: don't quote decrypted payload in icmpv6 errors |
|  | CVE-2026-157463 | `098c4ae912cd` | stable-queue | ipv4: icmp: don't quote decrypted payload in icmp errors |
|  | CVE-2026-157420 | `7fdccfe74edc` | stable-queue | efi: Don't destroy runtime workqueue on efisubsys_init() failure |
|  | CVE-2026-161652 | `6c940958950e` | stable-queue | pinctrl: qcom: fix a use-after-free bug in system shutdown path |
|  | CVE-2026-157380 | `4f29c96e9f07` | stable-queue | drm/amdkfd: Check ownership of device pages for DMA mapping |
|  | CVE-2026-157493 | `f62b22b69aef` | stable-queue | ext4: free fast commit replay state on failed mounts |
|  | CVE-2026-157490 | `2c1c8c412bb8` | stable-queue | ext4: propagate errors from fast commit bitmap rebuild |
|  | CVE-2026-157488 | `4a5cc4d1a7f0` | stable-queue | ext4: propagate errors from fast commit block cleanup |
|  | CVE-2026-157485 | `71d71bd5f9d0` | stable-queue | btrfs: fix double release of data space on failed direct IO COW write |
|  | CVE-2026-157491 | `180354ab292f` | stable-queue | ext4: drop extra ea_inode ref in cached-block reuse path |
|  | CVE-2026-156746 | `81fbc49e54cd` | stable-queue | usb: gadget: m66592-udc: Free the IRQ before unmapping registers |
|  | CVE-2026-157448 | `c781fc329528` | stable-queue | can: isotp: use a private mutex instead of lock_sock() |
|  | CVE-2026-157446 | `f7c5b6e19684` | stable-queue | can: raw: use a private mutex instead of lock_sock() |
|  | CVE-2026-157444 | `bcea265a4c04` | stable-queue | can: bcm: use a private mutex instead of lock_sock() |
|  | CVE-2026-156725 | `8a578fc474fc` | stable-queue | thermal: intel: hfi: Guard against uninitialised hfi_instance on allocation failure |
|  | CVE-2026-157417 | `878c885830ef` | stable-queue | dma-buf/dma-fence: Prevent misordering for error checks |
|  | CVE-2026-146251 | `00fdbd466ed9` | stable-queue | gpio: tps65910: Fix firmware node reference count underflow |
|  | CVE-2026-146250 | `8edce2e7f1d2` | stable-queue | gpio: arizona: Fix firmware node reference count underflow |
|  | CVE-2026-156721 | `a8e3a6453f2a` | stable-queue | spi: omap2-mcspi: lock the DMA request bit updates |
|  | CVE-2026-157350 | `8709574b0389` | stable-queue | usb: gadget: uvc: fix dwFrameInterval array leak on frame removal |
|  | CVE-2026-161664 | `e1af5eba00a4` | stable-queue | usb: gadget: r8a66597: free the IRQ before deleting the timer |
|  | CVE-2026-156724 | `e7d2f93a4426` | stable-queue | phy: rockchip: inno-hdmi: Fix potential stale clock provider |
|  | CVE-2026-156722 | `65f634533c8e` | stable-queue | thunderbolt: Keep the USB4 port when component_add() fails |
|  | CVE-2026-156712 | `19a98978259e` | stable-queue | fuse: don't truncate under a shared inode lock in fuse_direct_IO() |
|  | CVE-2026-161615 | `0fba90969c68` | stable-queue | can: gw: reject frame format changes in UID updates |
|  | CVE-2026-161614 | `9b66149381eb` | stable-queue | can: j1939: fix "struct j1939_ecu" refcount leak |
|  | CVE-2026-161612 | `ee553219316d` | stable-queue | Drivers: hv: util: Fix transport teardown on util_probe() failure |
|  | CVE-2026-161605 | `d80805f5e466` | stable-queue | platform/loongarch: laptop: Fix backlight device lifetime on unload |
|  | CVE-2026-161598 | `1538059fcfef` | stable-queue | gpio: grgpio: compare the irqmap size with the number of entries used |
|  | CVE-2026-161597 | `d001dd2545e7` | stable-queue | gpio: grgpio: reject irqmap values outside the uirqs array |
|  | CVE-2026-157848 | `4e0acf8baf5f` | stable-queue | hwmon: (adt7462) Handle TOCTOU in fan_show() |
|  | CVE-2026-157845 | `06a514a3a800` | stable-queue | hwmon: (lm93) fix out-of-bounds read of lm93_interval_map |
|  | CVE-2026-157832 | `45bacdddb52a` | stable-queue | net: x25: serialize route updates with device teardown |
|  | CVE-2026-157831 | `bce99a83cb7e` | stable-queue | vhost-vdpa: use vma_lookup() in vhost_vdpa_va_map() |
|  | CVE-2026-157637 | `5fa1d7b4f529` | stable-queue | tcp: Don't queue skb to listener's backlog. |
|  | CVE-2026-99380 | `83d0d5e0ca22` | stable-queue | smb: client: validate NT transaction response layout and offsets |
|  | CVE-2026-146300 | `35fbc5a85891` | stable-queue | perf/core: Cancel hrtimer on perf_pmu_unregister() |
|  | CVE-2026-146298 | `c9ef606bc68a` | stable-queue | perf/core: Don't let BPF programs read an uninitialized sample address |
|  | CVE-2026-146296 | `dd1e556d9a5a` | stable-queue | perf/core: Fix perf_pmu_register() sysfs race |
|  | CVE-2026-146292 | `831f98ccaebd` | stable-queue | pmdomain: core: clear states after freeing them |
|  | CVE-2026-157486 | `6b456f4640f5` | stable-queue | btrfs: fix a livelock in wait_for_commit() on PREEMPT_RT |
|  | CVE-2026-146273 | `fecd3599f212` | stable-queue | ksmbd: ignore the allocation size create context on a read-only share |
|  | CVE-2026-146301 | `85f055e32e9f` | stable-queue | misc: fastrpc: fix NULL rpdev dereference when session alloc fails |
|  | CVE-2026-146357 | `22b19cf2f74a` | stable-queue | Input: applespi - disable touchpad registration work on removal |
|  | CVE-2026-146297 | `5637dd68129a` | stable-queue | perf/core: Drop css refcount on perf_cgroup_ensure_storage() failure |
|  | CVE-2026-146282 | `de870d5d7396` | stable-queue | selinux: prevent stale AVC insertions after policy changes |
|  | CVE-2026-146278 | `6a471ad2f7da` | stable-queue | selinux: zero-initialize permission name array in masked av dump |
|  | CVE-2026-157464 | `2cca0ee2bc1f` | stable-queue | ipv6: don't send redirects for decrypted skbs |
|  | CVE-2026-146284 | `9b69b178aa4a` | stable-queue | mptcp: wake up blocked senders when no sf left |
|  | CVE-2026-146324 | `49a768272ae1` | stable-queue | nvme: limit Write Zeroes to 65536 logical blocks |
|  | CVE-2026-146353 | `5c49f10c44a5` | stable-queue | Input: stinger - zero-initialise driver state in stinger_connect() |
|  | CVE-2026-146242 | `2caf66eca1bc` | stable-queue | can: bcm: do not remove the procfs entry in bcm_notify() |
|  | CVE-2026-146303 | `f116b7202308` | stable-queue | misc: fastrpc: avoid duplicate DMA mappings in fastrpc_create_maps() |
|  | CVE-2026-161744 | `e8ac43ce9e5e` | stable-queue | misc: fastrpc: remove dead context drain in fastrpc_user_free() |
|  | CVE-2026-161668 | `3552d128d3d3` | stable-queue | memstick: r592: shut down the detect timer on removal |
|  | CVE-2026-146327 | `083775310ce4` | stable-queue | nvme-multipath: delete the ANATT timer after draining ana_work |
|  | CVE-2026-157819 | `9ac1ad9f9554` | stable-queue | nvmem: retain the provider node until device release |
|  | CVE-2026-146328 | `d2590da0412e` | stable-queue | nvme-fcloop: initialize port structures before publishing them |
|  | CVE-2026-146385 | `26ad5e531d98` | stable-queue | uprobes: Skip remove_breakpoint() if UPROBE_COPY_INSN is not set |
|  | CVE-2026-157818 | `af26326fe131` | stable-queue | virtiofs: fix DAX range leak on unmount |
|  | CVE-2026-161641 | `0311dc00b4c1` | stable-queue | mptcp: pm: kernel: c-flag: keep local_addr_used in sync |
|  | CVE-2026-157816 | `7985dcee602d` | stable-queue | watchdog: dw_wdt: manage reset line during system suspend/resume |
|  | CVE-2026-157815 | `dbece9ccb781` | stable-queue | watchdog: dw_wdt: Guard shared IRQ handler during system suspend and resume |
|  | CVE-2026-157812 | `ba86e97e95be` | stable-queue | s390/tape: Cancel delayed work on device removal |
|  | CVE-2026-157809 | `ddee1e5c8c39` | stable-queue | i2c: imx: do not carry the interrupt status over to the next transfer |
|  | CVE-2026-157808 | `a73c61c59bf9` | stable-queue | i2c: mediatek: reset hardware before unmapping and freeing DMA buffers |
|  | CVE-2026-157807 | `64d3fa5a315e` | stable-queue | i2c: mxs: terminate and unmap DMA before releasing bounce buffer |
|  | CVE-2026-157781 | `ef5aea4d0185` | stable-queue | drm/amd/display: Give an unallocated MST payload no old time slots |
|  | CVE-2026-157776 | `d2000735150e` | stable-queue | ARM: 9527/1: nwfpe: use task_pt_regs() to find user registers |
|  | CVE-2026-157774 | `b627ad506463` | stable-queue | KVM: x86: Don't fall back to hrtimer when switching from hrtimer to hv timer |
|  | CVE-2026-157773 | `3392dfdf8658` | stable-queue | KVM: x86: Force one-shot if the guest puts the local APIC timer into a reserved mode |
|  | CVE-2026-157772 | `ea0a7cfb015b` | stable-queue | KVM: x86: Cancel the HV timer when updating the divide count |
|  | CVE-2026-157749 | `4f4cc34b3d23` | stable-queue | vfio/ccw: Flush notoper_work before returning from reset |
|  | CVE-2026-157748 | `c187bb58a2ca` | stable-queue | ASoC: fsl_sai: Enter cache-only mode before disabling clocks |
|  | CVE-2026-157747 | `035e85510185` | stable-queue | macvlan: reset conntrack on broadcast delivery |
|  | CVE-2026-157743 | `cdf370cd9feb` | stable-queue | drm/i915/perf: Remove sysfs group on OA config idr_alloc() failure |
|  | CVE-2026-157739 | `3626f6e14648` | stable-queue | tcp: Don't allow changing l3mdev between bind() and listen(). |
|  | CVE-2026-157736 | `5be101d64ca8` | stable-queue | perf/x86/intel/uncore: Fix use-after-free in uncore_type_exit() |
|  | CVE-2026-157735 | `868e8aec9a06` | stable-queue | kernfs: deactivate a new node before publishing its id |
|  | CVE-2026-157730 | `e433a92d8656` | stable-queue | tsacct: don't read the leader of a reaped thread |
|  | CVE-2026-157727 | `98ef9df1c031` | stable-queue | kernfs: fix a race on the count of mmapped files |
|  | CVE-2026-157726 | `4ad0bfe9eb2d` | stable-queue | tls: fix length underflow in tls_enc_record() |
|  | CVE-2026-157725 | `f6e87caf0e30` | stable-queue | tun: disallow CAIF and InfiniBand link types in TUNSETLINK |
|  | CVE-2026-157724 | `1bb44bc0dbf2` | stable-queue | net/sched: taprio: fix race between taprio_change() and advance_sched() |
|  | CVE-2026-157723 | `3eebbf8fa996` | stable-queue | veth: order rx_notify_masked store before __napi_schedule() |
|  | CVE-2026-157722 | `d8dc2869c0cb` | stable-queue | veth: order rx_notify_masked store in the veth_poll() re-arm path |
|  | CVE-2026-157719 | `27791b886049` | stable-queue | gpio: uniphier: Use raw spinlock for register updates |
|  | CVE-2026-157717 | `b8803d4874ac` | stable-queue | tap: clamp zero-copy copylen to remaining payload length |
|  | CVE-2026-157708 | `41c6ccdec670` | stable-queue | veth: wait for in-flight XDP before unregistering rxq with GRO on |
|  | CVE-2026-157705 | `f1dc90163e7e` | stable-queue | tipc: fix memory leak in tipc_node_xmit() |
|  | CVE-2026-157703 | `d36794e01533` | stable-queue | nospec: hide the resulting array index mask from the compiler too |
|  | CVE-2026-46130 | `430a05cb926f` | stable-queue | dm-verity-fec: fix reading parity bytes split across blocks (take 3) |
|  | CVE-2026-157680 | `35c42b20ac87` | stable-queue | wifi: mac80211: clear the MBSSID options when starting an AP fails |
|  | CVE-2026-157667 | `a2966c7be52f` | stable-queue | vsock: only undo SS_CONNECTING when connect() fails |
|  | CVE-2026-157663 | `d988860c9329` | stable-queue | tcp: Don't bypass GTSM check for reqsk in tcp_v[46]_rcv(). |
|  | CVE-2026-157662 | `a5da643d2a8a` | stable-queue | tcp: Check ip_sk_accept_pmtu() in tcp_v4_err(). |
|  | CVE-2026-157661 | `5e5ef708e7ca` | stable-queue | tcp: Pass inet_sdif() to __inet_lookup_established() in tcp_v4_err(). |
|  | CVE-2026-157653 | `86639dd80105` | stable-queue | net: stmmac: remove STMMAC_DOWN |
|  | CVE-2026-157651 | `ba743a69106a` | stable-queue | net/mlx5e: Fix channel stall after NAPI moves to another CPU |
|  | CVE-2026-157650 | `2a9607fbde2d` | stable-queue | af_packet: prepare the virtio header before reserving an RX frame |
|  | CVE-2026-157649 | `fa381479d45d` | stable-queue | tls: avoid recursion in tls_rx_rec_wait() |
|  | CVE-2026-157642 | `e048a66805d8` | stable-queue | netfilter: nf_conntrack_reasm: do not set transport header to fragment header |
|  | CVE-2026-157641 | `2a8133b10d21` | stable-queue | net/mlx5: Enter error state on surprise removal |
|  | CVE-2026-157635 | `4bb63ec3463a` | stable-queue | drm/i915/guc: Use a delayed wakeref put in guc_engine_busyness() |
|  | CVE-2026-157634 | `6a380c118877` | stable-queue | drm/i915/pmu: Use a delayed wakeref put in get_rc6() |
|  | CVE-2026-157632 | `a36b5f39809d` | stable-queue | drm/i915/guc: Reject unsolicited deregister-done G2H |
|  | CVE-2026-157630 | `a21be382802e` | stable-queue | bnxt_en: stop DMA before releasing rings the firmware did not free |
|  | CVE-2026-157629 | `1bea2c32f236` | stable-queue | bnxt_en: refuse to open a device with stopped DMA |
|  | CVE-2026-157628 | `39938b43216c` | stable-queue | net: update RX queue kobjects during device unregistration |
|  | CVE-2026-157615 | `6f85bca6e8f0` | stable-queue | perf: Fix use-after-free read of ctx->task in event_function_call() |
|  | CVE-2026-157614 | `5e41512e1134` | stable-queue | btrfs: fix zeroing tail of copied inline extent when reflinking |
|  | CVE-2026-157601 | `ac39883b9532` | stable-queue | RDMA/bnxt_re: Bound FRMR page list by max_num_sg |
|  | CVE-2026-157600 | `d706625c62b4` | stable-queue | RDMA/irdma: Fix FRWR logic for PAGE_SIZE > 4K |
|  | CVE-2026-157599 | `cefc2270e42b` | stable-queue | RDMA/irdma: Fix paged PBLE and virtual AEQ for PAGE_SIZE > 4K |
|  | CVE-2026-157591 | `7c036a39ba29` | stable-queue | bpf, sockmap: Give no progs to a TCP listener |
|  | CVE-2026-157590 | `4aeaad1c536e` | stable-queue | bpf, sockmap: Check the target of an egress redirect before each send |
|  | CVE-2026-157587 | `12c45473dfe7` | stable-queue | bpf, sockmap: Reset the copy position when corking |
|  | CVE-2026-157582 | `0048086bd361` | stable-queue | bpf, sockmap: Clear the end mark of elements added by push and pop |
|  | CVE-2026-157580 | `997ca6555b9f` | stable-queue | RDMA/uverbs: Zero the QP attrs in ib_uverbs_query_qp |
|  | CVE-2026-157575 | `6fe08320c38c` | stable-queue | iomap: don't punch delalloc under a dirty EOF block |
|  | CVE-2026-157574 | `d9a1bd14caf5` | stable-queue | Bluetooth: hci_conn: Initialize the device before hash insertion |
|  | CVE-2025-39861 | `28010791193a` | stable-queue | Bluetooth: vhci: Prevent use-after-free by removing debugfs files early |
|  | CVE-2026-157573 | `58d8a0955065` | stable-queue | Bluetooth: vhci: Flush suspend work after removing debugfs |
|  | CVE-2026-157568 | `f3183d7ad101` | stable-queue | Bluetooth: hci_sync: Drop the command's sk reference |
|  | CVE-2026-157555 | `5aac571d9190` | stable-queue | ipv6: ioam6: do not modify shared tuninfo eh.nexthdr |
|  | CVE-2026-157545 | `5e9b2ad9b838` | stable-queue | net/mlx5e: rep, Fix races between devcom PAIR event and uplink close |
|  | CVE-2026-157544 | `1f150a0bb8a1` | stable-queue | Bluetooth: hci_conn: Free the unset handle when adding a connection fails |
|  | CVE-2026-157541 | `686b5f47f8cc` | stable-queue | net: stmmac: Clear DMA errors for multi-channel interrupts |
|  | CVE-2026-157530 | `cd057fd9c742` | stable-queue | amt: stop receiving before amt_dev_stop() tears down its state |
|  | CVE-2026-157529 | `5931fd2440de` | stable-queue | amt: fix use-after-free when a Membership Update re-arms a freed tunnel |
|  | CVE-2026-157528 | `b4fa7f8daed6` | stable-queue | amt: reject a gateway Query or Data from 0.0.0.0 before a relay is learned |
|  | CVE-2026-157527 | `8ddd3a1c207f` | stable-queue | amt: create relay tunnels only from authenticated Updates |
|  | CVE-2026-161749 | `fa472d53d9b7` | stable-queue | tcp: clamp RTT samples in tcp_rtt_estimator() |
|  | CVE-2026-157519 | `9eb7e9068b26` | stable-queue | tracing: Restrict perf filters that read kernel strings |
|  | CVE-2026-157514 | `7b42853f32d9` | stable-queue | ext4: report unwritten extent conversion failures as writeback errors |
|  | CVE-2026-157505 | `cd169c27f0ab` | stable-queue | ext4: track zeroed out blocks of unwritten extents for fast commit |
|  | CVE-2026-157452 | `ffe0f6f3e264` | stable-queue | ALSA: core: seq: Fix race at SNDRV_SEQ_IOCTL_SET_QUEUE_TIMER ioctl |
|  | CVE-2026-157451 | `0d5c19158682` | stable-queue | ALSA: ctxfi: wait for a running system-timer callback in the free path |
|  | CVE-2026-157432 | `fb8fd1da808f` | stable-queue | scsi: target: core: Compare all six ISID bytes when identifying a nexus |
|  | CVE-2026-157413 | `e4284bb8eb05` | stable-queue | tee: shm: don't warn on an oversized page array in register_shm_helper() |
|  | CVE-2026-157387 | `affd5345aa4f` | stable-queue | drm/amdkfd: Fix a race issue at svm_migrate_copy_to_ram() error path |
|  | CVE-2026-157384 | `389ce3e5088d` | stable-queue | drm/amdkfd: fix use-after-free in create_process() error path |
|  | CVE-2026-157382 | `e88805eec297` | stable-queue | drm/amdkfd: Swap order of svm_range_dma_unmap_dev and migrate_vma_finalize |
|  | CVE-2026-156754 | `21fcab32394f` | stable-queue | usb: gadget: tegra-xudc: Unregister VBUS notifier |
|  | CVE-2026-156753 | `e2fe662f2f10` | stable-queue | usb: gadget: tegra-xudc: Disable reset delayed works |
|  | CVE-2026-156743 | `b5ffda46ae0d` | stable-queue | usb: gadget: pch_udc: Disable VBUS work before removing the gadget |
|  | CVE-2026-161646 | `ba6618a1e7c0` | stable-queue | phy: exynos5-usbdrd: Use dynamic phy_cfg size to prevent OOB access |
|  | CVE-2026-146376 | `9015a3b827ae` | stable-queue | net/rds: tcp: bound the memory held for an incoming message |
|  | CVE-2026-146373 | `7a4b2f431908` | stable-queue | net: don't fragment decrypted skbs |
|  | CVE-2026-146339 | `b2500658fed1` | stable-queue | memstick: mspro_block: wait for running dispatches in mspro_block_stop() |
|  | CVE-2026-146299 | `037a68742191` | stable-queue | perf/core: Check perf_allow_kernel() in PERF_EVENT_IOC_SET_FILTER |
|  | CVE-2026-146289 | `0d3e282cfc35` | stable-queue | mptcp: limit an orphan probing a zero window |
|  | CVE-2026-146288 | `8d0127f2d6f4` | stable-queue | mptcp: count orphans as TCP does |
|  | CVE-2026-146283 | `0d688f79f675` | stable-queue | selinux: do not cache permissive grants after enabling enforcing mode |
|  | CVE-2026-146271 | `00f21240b7d3` | stable-queue | smb: client: use a counter for the nonce of encrypted messages |
|  | CVE-2026-146266 | `108fabae9ab2` | stable-queue | smb: smbdirect: use separate cqes for MR registration and invalidation |
|  | CVE-2026-146263 | `bb1a167d17eb` | stable-queue | smb: smbdirect: don't expose DMA addresses as iova of our MRs |
|  | CVE-2026-157806 | `d4f750317ec2` | stable-queue | i2c: muxes: pca954x: free parent IRQ before dismantling IRQ domain |
|  | CVE-2026-157805 | `8ce544de43bf` | stable-queue | vdpa/mlx5: Bound the KLM count of the user MR |
|  | CVE-2026-97565 | `e6142a8bfc23` | stable-queue | smb: client: reject short READ responses in CIFSSMBRead() |
|  | CVE-2026-97563 | `5be5bdda5863` | stable-queue | smb: client: reject out-of-bounds DataOffset in CIFSSMBRead() |
|  | CVE-2026-157839 | `e84bb99b8176` | stable-queue | tcp: fix IPv4/IPv6 type confusion on receive |
|  | CVE-2026-157834 | `09462829c7cb` | stable-queue | mm/huge_memory: order the MMF_HUGE_ZERO_FOLIO test before the huge_zero_folio load |
|  | CVE-2026-161599 | `05a86b7a2153` | stable-queue | gpio: davinci: Validate ngpio against MAX_REGS_BANKS in davinci_gpio_probe() |
|  | CVE-2026-161613 | `1624c4127d3a` | stable-queue | s390/zcrypt: Put the opened zcdn device in zcrypt_release() |
|  | CVE-2026-161607 | `4ac90b9c4e94` | stable-queue | kernfs: check the active count only before a node's first activation |
|  | CVE-2026-157849 | `90c87ac3faf1` | stable-queue | gpiolib: Avoid undersized array bitmap in set fastpath |
|  | CVE-2026-157847 | `cdf37e29ae89` | stable-queue | hwmon: (aspeed-pwm-tacho) init cooling device before publishing |
|  | CVE-2026-157844 | `4ed2256743af` | stable-queue | hwmon: (max6639) Fix NULL pointer dereference in suspend/resume |
|  | CVE-2026-157843 | `d6353831588b` | stable-queue | hwmon: (npcm750-pwm-fan) Allocate persistent IRQ names |
|  | CVE-2026-157701 | `c71970a5af4a` | stable-queue | iomap: only poll direct I/O that is a single bio |
|  | CVE-2026-157793 | `c98b3663acd3` | stable-queue | pmdomain: ti: Unregister TI SCI power domains on removal |
|  | CVE-2026-157792 | `321505360ca3` | stable-queue | pmdomain: actions: Fix potential stale domains on probe failure |
|  | CVE-2026-157791 | `c352eff001cd` | stable-queue | pmdomain: arm: Unregister SCPI domains on removal |
|  | CVE-2026-157790 | `f7185c1b07dc` | stable-queue | pmdomain: imx8mp-blk-ctrl: fix suspend/resume order |
|  | CVE-2026-143559 | `26b8f029ce52` | stable-queue | mm: limit pagecache folio refcount when mapping pages |
|  | CVE-2026-143558 | `c6c9a4c1c9a1` | stable-queue | mm: limit pagecache folio refcount when splicing into pipes |
|  | CVE-2026-143557 | `2d9bcd380585` | stable-queue | mm/gup: limit pagecache folio refcount when grabbing references |
|  | CVE-2026-146038 | `ee5c8fcd0263` | stable-queue | net: skbuff: limit folio refcount when copying skb frag references |
|  | CVE-2026-161618 | `c4c0e59c6b75` | stable-queue | net: skbuff: limit folio refcount when rearranging skb frags |
|  | CVE-2026-146177 | `7cdb6670b716` | stable-queue | net: skbuff: limit folio refcount when splicing pages into skbs |
| set adds bug 7cdb6670b716 | CVE-2026-157706 | `165445225ae2` | stable-queue | tcp: fall back to a copy at the folio refcount limit |
|  | CVE-2026-157775 | `b8d5fa9aed0d` | stable-queue | KVM: x86/mmu: Allocate shadow paging metadata under slots_lock, not slots_arch_lock |
|  | CVE-2026-157770 | `fb92b5981ae3` | stable-queue | KVM: arm64: Fix THP block mapping when the PMD level is folded |
|  | CVE-2026-157846 | `b52d535e548a` | stable-queue | hwmon: (core) Only set show/store callbacks when permissions allow |
|  | CVE-2026-64525 | `3e5241731847` | stable-queue | xfrm: move policy_bydst RCU sync from per-netns .exit to .pre_exit |
|  | CVE-2026-157738 | `c104c8e6afc3` | stable-queue | tcp: Use icsk_bind_hash->l3mdev in __inet_bhash2_update_saddr() and __inet_inherit_port(). |
|  | CVE-2026-99381 | `531aa4239b0d` | stable-queue | smb: client: reject short or out-of-range FIND response parameters |
|  | CVE-2026-98802 | `8ae3f4067ba4` | stable-queue | seg6: ensure packet data is writable before modifying SRH and IPv6 DA |
|  | CVE-2026-74677 | `fde39b8a5217` | stable-queue | net: usb: ipheth: fix carrier_work UAF on disconnect |
|  | CVE-2024-27023 | `855678ed8534` | mainline | md: Fix missing release of 'active_io' for flush |
|  | CVE-2024-41149 | `85672ca9ceea` | mainline | block: avoid to reuse `hctx` not removed from cpuhp callback list |
|  | CVE-2026-93184 | `3359ba93d01a` | mainline | ASoC: fsl_audmix: rework runtime PM handling in probe |
|  | CVE-2026-68245 | `04cc4aa3617b` | mainline | drm/amdgpu: fix lifetime issue of amdgpu_vm_get_task_info_pasid() |
|  | CVE-2026-80579 | `95e647d2a530` | mainline | fbdev: clear fb_info->mode before deleting a videomode |
|  | CVE-2026-90199 | `20fd9f64c005` | mainline | fs/ntfs3: reject out-of-range evcn in mi_enum_attr() |
|  | CVE-2026-98161 | `c644a2f8fef5` | mainline | nvdimm: pmem: keep PREFLUSH before data writes |
|  | CVE-2026-139071 | `3982d2eeb1bd` | mainline | media: streamzap: Add missing rc_unregister_device() |
|  | CVE-2026-99464 | `af452b9e0133` | mainline | media: redrat3: fix UAF in probe error path leaving rc device registered |
|  | CVE-2026-98355 | `99c24a8968eb` | mainline | RDMA/rtrs: guard against null kobj name |
|  | CVE-2026-98058 | `d05524794240` | mainline | bpf: Mark syscall helpers as sleepable |
|  | CVE-2026-98321 | `cbdd39ce4253` | mainline | netfilter: nf_nat: unregister and release hooks on error |
|  | CVE-2026-98292 | `8879e3e0a84a` | mainline | Bluetooth: btmtksdio, btmtkuart: validate WMT event length before struct access |
|  | CVE-2026-98285 | `2842ce397dd0` | mainline | net: bridge: vlan: fix bugs caused by switchdev deletion errors |
|  | CVE-2026-98740 | `b62a264163ca` | mainline | EDAC/altera: Drop __init from ECC setup paths for re-probe safety |
|  | CVE-2026-98810 | `6f63e919fe1e` | mainline | wifi: mac80211: fix slab-out-of-bounds read in ieee80211_monitor_select_queue() |
|  | CVE-2026-98966 | `184b5ddf82d4` | mainline | bonding: fix the program leak when XDP is replaced |
|  | CVE-2026-99953 | `49184daab016` | mainline | exportfs: Release the get_name() directory file synchronously |
|  | CVE-2026-99908 | `e389ae428847` | mainline | tick/nohz: Reevaluate the tick for kicks flushed outside hardirq |
|  | CVE-2026-161729 | `90224f13bdc7` | mainline | bpf: Don't use an unset inner transport header |
|  | CVE-2024-27080 | `978b63f7464a` | stable-list | btrfs: fix race when detecting delalloc ranges during fiemap |
|  | CVE-2024-40965 | `4268254a3948` | stable-list | i2c: lpi2c: Avoid calling clk_get_rate during transfer |
|  | CVE-2024-40965 | `—` | claude | i2c: lpi2c: lock the peripheral clock rate in probe |
|  | CVE-2026-64109 | `be309f8eae8b` | stable-list | af_unix: Fix UAF read of tail->len in unix_stream_data_wait() |
|  | CVE-2026-80999 | `fb58b6a696b3` | stable-list | net: dsa: realtek: use gpiod_set_value_cansleep for reset GPIO |
|  | CVE-2026-80999 | `—` | claude | net: dsa: realtek: use gpiod_set_value_cansleep() in remove |
|  | CVE-2026-93216 | `90f095b816e2` | stable-list | mm/page_owner: use memcg_data snapshot to avoid TOCTOU in print_page_owner_memcg() |
|  | CVE-2026-98509 | `e4812ab8e6b1` | stable-list | drm/virtio: Refactor and optimize job submission code path |
|  | CVE-2026-98509 | `b74aad23d99b` | claude | drm/virtio: fix memory leak of fence event on execbuffer |
|  | CVE-2026-99342 | `eacdb76c5f04` | stable-list | KVM: x86/xen: Enforce 4-byte alignment of vcpu_info registration |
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
|  | CVE-2025-23132 | `eb85c2410d6f` | claude | f2fs: quota: fix to avoid warning in dquot_writeback_dquots() |
|  | CVE-2025-23130 | `48ea8b200414` | claude | f2fs: fix to avoid panic once fallocation fails for pinfile |
|  | CVE-2025-22125 | `e879a0d9cb08` | claude | md/raid1,raid10: don't ignore IO flags |
|  | CVE-2025-22125 | `—` | claude | md/raid1: fix data lost for writemostly rdev |
|  | CVE-2025-22125 | `9f346f7d4ea7` | claude | md/raid1,raid10: don't handle IO error for REQ_RAHEAD and REQ_NOWAIT |
|  | CVE-2025-22125 | `5fa31c499281` | claude | md/raid1,raid10: strip REQ_NOWAIT from member bios |
|  | CVE-2025-21976 | `—` | claude | fbdev: hyperv_fb: Simplify hvfb_putmem |
|  | CVE-2025-21976 | `ea2f45ab0e53` | claude | fbdev: hyperv_fb: Allow graceful removal of framebuffer |
|  | CVE-2025-37834 | `5f5ee52d4f58` | claude | mm/hwpoison: introduce folio_contain_hwpoisoned_page() helper |
|  | CVE-2025-37834 | `1b0449544c64` | claude | mm/vmscan: don't try to reclaim hwpoison folio |
|  | CVE-2025-37834 | `—` | claude | mm/vmscan: fix hwpoisoned large folio handling in shrink_folio_list |
|  | CVE-2025-38426 | `5df0d6addb7e` | claude | drm/amdgpu: Add basic validation for RAS header |
|  | CVE-2025-37777 | `21a4e47578d4` | claude | ksmbd: fix use-after-free in __smb2_lease_break_noti() |
|  | CVE-2025-37777 | `a89f5fae998b` | claude | ksmbd: add free_transport ops in ksmbd connection |
|  | CVE-2025-37800 | `04d3e5461c1f` | claude | driver core: introduce device_set_driver() helper |
|  | CVE-2025-37800 | `18daa52418e7` | claude | driver core: fix potential NULL pointer dereference in dev_uevent() |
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
|  | CVE-2025-38717 | `52565a935213` | claude | net: kcm: Fix race condition in kcm_unattach() |
|  | CVE-2025-39990 | `e4414b01c1cd` | claude | bpf: Check the helper function is valid in get_helper_proto |
|  | CVE-2025-40025 | `c18ecd99e0c7` | claude | f2fs: fix to do sanity check on node footer for non inode dnode |
|  | CVE-2025-39927 | `15f519e9f883` | claude | ceph: fix race condition validating r_parent before applying state |
|  | CVE-2025-39947 | `6b4be64fd9fe` | claude | net/mlx5e: Harden uplink netdev access against device unbind |
|  | CVE-2025-40333 | `23361bd54966` | claude | f2fs: fix infinite loop in __insert_extent_tree() |
|  | CVE-2025-39961 | `1e56310b40fd` | claude | iommu/amd/pgtbl: Fix possible race while increase page table level |
|  | CVE-2025-40355 | `c7fbb8218b4a` | claude | sysfs: check visibility before changing group attribute ownership |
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
|  | CVE-2026-23393 | `3715a0085531` | claude | bridge: cfm: Fix race condition in peer_mep deletion |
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
|  | CVE-2026-53091 | `35d2d6e5ac0d` | claude | net: reject a negative TCP header offset in qdisc_pkt_len_segs_init() |
|  | CVE-2026-53115 | `6c8dfb036273` | claude | bus: fsl-mc: use generic driver_override infrastructure |
|  | CVE-2026-53118 | `85bb534ff12a` | claude | vdpa: use generic driver_override infrastructure |
|  | CVE-2026-53117 | `ac4d8bb6e2e1` | claude | s390/cio: use generic driver_override infrastructure |
|  | CVE-2026-53120 | `10a4206a2401` | claude | PCI: use generic driver_override infrastructure |
|  | CVE-2026-64079 | `8e72510db9fa` | claude | netfilter: x_tables: allow initial table replace without emitting audit log message |
|  | CVE-2026-64079 | `b62eb8dcf2c4` | claude | netfilter: x_tables: allocate hook ops while under mutex |
|  | CVE-2026-64241 | `950007767823` | claude | gpio: rockchip: teardown bugs and resource leaks |
|  | CVE-2026-80676 | `331d8900121a` | claude | Drivers: hv: vmbus: use generic driver_override infrastructure |
|  | CVE-2026-97424 | `e3829992dd9f` | claude | drm/amdgpu/ras: add ras_suspend callback and use it for cp_ecc_error_irq |
|  | CVE-2026-63805 | `4e67f504ee9d` | claude | crypto: nx - fix nx_crypto_ctx_exit argument |
|  | CVE-2026-98906 | `aa97f11a76e5` | claude | net: lan966x: restore RX state on reload failure |
|  | CVE-2026-98906 | `59c3d55a946c` | claude | net: lan966x: fix use-after-free and leak in |
|  | CVE-2026-74272 | `4dd86ca99ffc` | claude | cxl/region: Resolve region deletion races |
|  | CVE-2026-72454 | `650716f23eac` | claude | i3c: mipi-i3c-hci: Fix race in i3c_hci_addr_to_dev() |
|  | CVE-2026-98903 | `5ccea7eacb77` | claude | mailbox: imx: Add a channel shutdown field |
|  | CVE-2026-98904 | `1f602619e408` | claude | mailbox: imx: Use devm_pm_runtime_enable() |
|  | CVE-2026-63819 | `8712353ed80f` | claude | f2fs: fix to do sanity check on f2fs_get_node_folio_ra() |
|  | CVE-2026-64513 | `c7722e5e1dae` | claude | KVM: x86: Move update_cr8_intercept() to lapic.c |
|  | CVE-2026-64513 | `bb365a506b1e` | claude | KVM: x86: Unconditionally recompute CR8 intercept on PPR update |
|  | CVE-2026-89899 | `0fbd5c232702` | claude | media: cec: disable delayed work before freeing an interrupted transmit |
|  | CVE-2026-72397 | `828cd614e2af` | claude | hwmon: (pmbus/core) honor vrm_version in pmbus_data2reg_vid() |
|  | CVE-2026-98937 | `a4573a3838ae` | claude | perf/core: Check kernel access when kernel callchains are requested |
|  | CVE-2026-93154 | `097f50384e18` | claude | RDMA/irdma: Deduplicate the irdma_del_memlist logic |
|  | CVE-2026-93154 | `a7d0a6b58256` | claude | RDMA/irdma: Add a refcount to track user ring MR associations |
|  | CVE-2026-93154 | `971e99623ed7` | claude | RDMA/irdma: Add irdma_cq fields to track pbl allocations |
|  | CVE-2026-93154 | `f67d8a08f60c` | claude | RDMA/irdma: Add refcounting to user ring MRs |
|  | CVE-2026-68470 | `57d503ce32ec` | claude | wifi: mac80211: validate extension-frame layout before RX |
|  | CVE-2026-89722 | `dc76258d0132` | claude | PCI/sysfs: Fix out-of-bounds read in pci_write_legacy_io() |
|  | CVE-2026-93099 | `2566b5cd6a27` | claude | fs/resctrl: Fix UAF from worker threads when domains are removed |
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
|  | CVE-2026-80728 | `b96c529cd255` | claude | Revert "drm/amdgpu: fix aperture mapping leak" |
|  | CVE-2026-89913 | `f5b8f203bfc0` | claude | KVM: arm64: vgic-v3: take an LPI reference in vgic_v3_save_pending_tables |
|  | CVE-2026-74753 | `fa091f46c383` | claude | perf: Reject exited events as group leaders |
|  | CVE-2026-89938 | `be61c8c62526` | claude | iio: chemical: atlas-sensor: use iio_trigger_poll_nested() to fix remove UAF |
|  | CVE-2026-80580 | `d15d51fb26e8` | claude | fbdev: bound mode sysfs output to the sysfs buffer |
|  | CVE-2026-89675 | `62c0f6eaf050` | claude | nfsd: fix UAF in async copy cancel and shutdown |
|  | CVE-2026-98156 | `6a736d2f9d0c` | claude | drm/virtio: use the DMA API for resource backing on Xen |
|  | CVE-2026-100072 | `a9ba4dd2f18b` | claude | ACPI: platform: Use acpi_bus_get_primary_device() |
|  | CVE-2026-80920 | `cd305ee3633a` | claude | io_uring: defer eventfd signaling when queued from a wakeup handler |
|  | CVE-2026-90154 | `c50e628122ae` | claude | ksmbd: scope session state changes to bound connections |
|  | CVE-2026-98148 | `cb732d027aa1` | claude | drm/gud: validate GUD_ROTATION_0 is present in supported rotations |
|  | CVE-2026-98142 | `92312d333bf7` | claude | drm/cirrus-qemu: Validate BAR0 size during probe |
|  | CVE-2026-98131 | `a5d946466a95` | claude | net: stmmac: fix dma mapping leak in stmmac_tso_xmit() |
|  | CVE-2026-98127 | `1519dc88c87f` | claude | smb/client: validate new EOF for insert range |
|  | CVE-2026-98111 | `a086c0892969` | claude | Bluetooth: btintel: validate version TLV value lengths |
|  | CVE-2026-98103 | `2987ee196c88` | claude | igmp: convert struct ip_sf_list to RCU |
|  | CVE-2026-98099 | `0c8f56c583c3` | claude | ipv6: mcast: use rcu_assign_pointer() for __rcu list updates |
|  | CVE-2026-98087 | `dae5c0292080` | claude | sched/rt,dl: Skip migrate-disabled tasks when picking a push candidate |
|  | CVE-2026-97600 | `ff5891b266a7` | claude | ieee802154: cc2520: fix FIFOP work use-after-free |
|  | CVE-2026-98073 | `debac3a20dec` | claude | net: Remove conflicting altnames for dying netns in __dev_change_net_namespace(). |
|  | CVE-2026-98056 | `4ed7f3d7d435` | claude | nvme: remove stale namespaces by NSID range during scan |
|  | CVE-2026-98041 | `e51179a4e098` | claude | bpf: Don't predict JMP32 pointer vs zero comparisons |
|  | CVE-2026-98033 | `b90c5d770dad` | claude | bpf: Preserve inner map identity in callback frames |
|  | CVE-2026-98034 | `ecdc5043794c` | claude | bpf: Mark NULL kptr stores precise |
|  | CVE-2026-98026 | `4b772869a1e5` | claude | net: bridge: mcast: properly convert mglist to rcu |
|  | CVE-2026-98021 | `1aa9e143bf51` | claude | net: reject oversized tx_queue_len at netlink parse time |
|  | CVE-2026-98019 | `1a3a10b030c9` | claude | bpf: mark a NULL call argument precise |
|  | CVE-2026-98003 | `00a7dd64888d` | claude | iommu/amd: Do not reallocate GA log buffers on resume |
|  | CVE-2026-97994 | `ccb1dc7c527f` | claude | vhost/vdpa: reject VRING_NUM larger than device max |
|  | CVE-2026-98101 | `c073d1b070f1` | claude | ipv6: mcast: use copy-on-write RCU updates in ip6_mc_source() |
|  | CVE-2026-98102 | `93b49239840b` | claude | ipv6: mcast: fix RCU list diversion in ip6_mc_del1_src() |
|  | CVE-2026-98043 | `67b529f521a6` | claude | bpf: Don't infer non-NULL from a pointer with an unbounded offset |
|  | CVE-2026-80785 | `061db6b7a910` | claude | fbdev: serialize mode sysfs access with lock_fb_info() |
|  | CVE-2026-97997 | `75d276e5bb68` | claude | virtio_ring: fix stale descriptor flags after a failed packed add |
|  | CVE-2026-97990 | `0d195797a80b` | claude | vdpa_sim_net: check TX pull result before RX copy |
|  | CVE-2026-97988 | `e4f4761879a2` | claude | vhost: invalidate vring access on IOTLB transitions |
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
|  | CVE-2026-90389 | `bace2010dd7a` | claude | md: scope memalloc_noio to allocation critical sections |
|  | CVE-2026-90333 | `68c5c42567bc` | claude | dm-integrity: replace forgeable discard filler with a keyed sector marker |
|  | CVE-2026-90333 | `59e6f919d77d` | claude | dm-integrity: fix buffer overflow with keyed discard |
|  | CVE-2026-98718 | `973ea70393e8` | claude | KVM: SEV: Do cache maintenance on the source VM *before* clearing SEV state |
|  | CVE-2026-68086 | `2dfe9f5c91d0` | claude | mm/khugepaged: write all dirty file folios when collapsing |
|  | CVE-2026-43137 | `16c589567a95` | claude | ASoC: SOF: Intel: hda: Fix NULL pointer dereference |
|  | CVE-2026-98067 | `82e664cf1219` | claude | erofs: disable LZ4 rolling decompression for now |
|  | CVE-2026-90227 | `b53d495c7f0d` | claude | nvme/ioctl: check SUBMIT_IO with nvme_cmd_allowed() |
|  | CVE-2026-74374 | `811545e0926d` | claude | md/raid1,raid10: fix error-path detection with md_cloned_bio() |
|  | CVE-2026-43362 | `d78840a6a38d` | claude | smb: client: fix in-place encryption corruption in SMB2_write() |
|  | CVE-2026-80636 | `35e21a4dccc5` | claude | netfilter: conntrack: revert ct extension genid infrastructure |
|  | CVE-2026-64160 | `2c8f4742bb76` | claude | netfs: Fix potential for tearing in ->remote_i_size and ->zero_point |
|  | CVE-2026-74638 | `4da94744707b` | claude | drm/v3d: Serialize the scheduler timeout handlers |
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
|  | CVE-2024-26944 | `1ec17ef59168` | claude | btrfs: zoned: fix use-after-free in do_zone_finish() |
|  | CVE-2026-98126 | `88972e357507` | claude | smb/client: validate new EOF for zero range |
|  | CVE-2025-38207 | `2b12d06c37fd` | claude | mm: fix uprobe pte be overwritten when expanding vma |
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
|  | CVE-2024-50211 | `b405c1e58b73` | claude | udf: refactor udf_next_aext() to handle error |
|  | CVE-2024-50211 | `c226964ec786` | claude | udf: refactor inode_bmap() to handle error |
|  | CVE-2024-50211 | `55dd5b4db3bf` | claude | udf: Make sure i_lenExtents is uptodate on inode eviction |
|  | CVE-2026-31527 | `813bbc4d33d2` | claude | hwmon: axi-fan: don't use driver_override as IRQ name |
|  | CVE-2026-31527 | `2b38efc05bf7` | claude | driver core: platform: use generic driver_override infrastructure |
|  | CVE-2026-90170 | `e9b33376bd07` | claude | ksmbd: validate ipc response length before dereferencing its fields |
|  | CVE-2024-26888 | `a6e06258f4c3` | claude | Bluetooth: msft: Fix memory leak |
|  | CVE-2026-99576 | `b9b036bd1e2c` | claude | f2fs: zone: fix to avoid bio split on sequential zone |
|  | CVE-2026-72463 | `8045c0df98d4` | claude | xfrm: Fix dev use-after-free in xfrm async resumption |
|  | CVE-2026-45901 | `30c4d7fb59ac` | claude | netfilter: nft_quota: use atomic64_xchg for reset |
|  | CVE-2026-45901 | `7f261bb906bf` | claude | netfilter: nf_tables: revert commit_mutex usage in reset path |
|  | CVE-2026-99294 | `1d47b55b36d2` | claude | netfilter: nft_fwd_netdev: use recursion counter in neigh egress path |
|  | CVE-2026-99725 | `1f1f8e8c5176` | claude | cipso: fix optlen corruption in cipso_v4_delopt() |
|  | CVE-2026-99482 | `c53791d673ed` | claude | ASoC: amd: ps: fix snd_acp63_remove() teardown ordering |
|  | CVE-2026-99571 | `2eeeaa9c1ff0` | claude | nvme-tcp: Validate the queue state under the queue lock in the address attribute |
|  | CVE-2026-99522 | `8a8088b899e4` | claude | RDMA/irdma: avoid use-after-free in icrdma_remove |
|  | CVE-2025-21907 | `b81679b1633a` | claude | mm: memory-failure: update ttu flag inside unmap_poisoned_folio |
|  | CVE-2025-39775 | `772e5b4a5e83` | claude | mm/mremap: fix WARN with uffd that has remap events disabled |
|  | CVE-2024-53177 | `a9685b409a03` | claude | smb: prevent use-after-free due to open_cached_dir error paths |
|  | CVE-2026-100057 | `2d36ec73836e` | claude | net: erspan: set lltx to avoid sch_direct_xmit deadlock |
|  | CVE-2026-138922 | `780cd10c8e78` | claude | crypto: sa2ul - Fix HMAC key preparation |
|  | CVE-2026-139080 | `415ad9147484` | mainline | ocfs2: reject inconsistent local xattr entries |
|  | CVE-2026-139085 | `79ff49a72c06` | claude | Bluetooth: L2CAP: fix race condition in l2cap_sock_shutdown() |
|  | CVE-2026-139087 | `fc9577079df8` | claude | minix: reject rmdir of a directory with a corrupted link count |
|  | CVE-2026-139553 | `c31bb839fb82` | claude | mm/memory_hotplug: fix missing rollback in __add_pages() |
|  | CVE-2026-143020 | `4fe2c2baad01` | claude | dm snapshot: split discards on chunk boundaries |
|  | CVE-2026-143150 | `62754aad50d0` | claude | tcp: fix request_sock use-after-free during Fast Open accept() |
|  | CVE-2026-143448 | `1894ed9a664d` | claude | RDMA/bnxt_re: Validate SRQ max_sge at create time |
|  | CVE-2026-143761 | `348597b22005` | claude | HID: magicmouse: disable the multitouch work on removal |
|  | CVE-2026-90256 | `2b66c83ff175` | claude | Bluetooth: L2CAP: use proto_lock for l2cap_data to fix l2cap_disconn_ind |
|  | CVE-2026-99285 | `bb061d3de417` | claude | netfilter: nft_byteorder: remove multi-register support |
|  | CVE-2026-99934 | `085bb18a0b91` | claude | scsi: sd: Mark the disk dead if runtime resume fails in sd_remove() |
|  | CVE-2026-143060 | `20bed0d6ff62` | claude | ksmbd: evaluate the DACL in order for explicit access requests |
|  | CVE-2025-39862 | `065c79df595a` | claude | wifi: mt76: mt7915: fix list corruption after hardware restart |
|  | CVE-2025-39862 | `5cebbd7a87df` | claude | wifi: mt76: fix wcid teardown ordering in mt76_reset_device() |
|  | CVE-2026-45973 | `ebc2164a4cd4` | claude | RDMA/mlx5: Fix UMR hang in LAG error state unload |
|  | CVE-2026-138919 | `cf533b4d3630` | claude | KVM: arm64: Validate the host vCPU's VM before reading it under pKVM |
|  | CVE-2026-139706 | `4cf50332b538` | claude | crypto: rsassa-pkcs1 - reject undersized keys when signing |
|  | CVE-2024-26962 | `41425f96d7aa` | claude | dm-raid456, md/raid456: fix a deadlock for dm-raid456 while io concurrent with reshape |
|  | CVE-2026-99792 | `2ff3730998b0` | claude | smb/server: prevent file publication after tree disconnect |
|  | CVE-2026-100053 | `c8b349f9daf6` | claude | ublk: let STOP_DEV cancel the server's commands before its release |
|  | CVE-2026-139079 | `33154da9f780` | claude | media: saa7134: Specify rc type at rc_allocate_type() |
|  | CVE-2026-139082 | `32d86e048d8e` | claude | Bluetooth: L2CAP: hold conn->lock for __l2cap_ecred_conn_rsp_defer |
|  | CVE-2026-139104 | `db2c610df81e` | claude | eth: bnxt: recycle agg buffers when Rx head buffer allocation fails |
|  | CVE-2026-139120 | `4fcc499ea9bc` | claude | blk-mq: set up a queue under tag_list_lock |
|  | CVE-2026-139126 | `24974185999f` | claude | blk-mq: don't trust the cookie in blk_mq_poll() |
|  | CVE-2026-139139 | `0de4e69cd021` | claude | ppp: linearize and segment bridged packets when required |
|  | CVE-2026-139142 | `1c1f51c3ee9c` | claude | net: bcmgenet: recover from a failed resume |
|  | CVE-2026-139188 | `c6648c9f3b51` | claude | net: harden qdisc_pkt_len_segs_init() against malicious GSO packets |
|  | CVE-2026-139325 | `9bdd5e7f5d83` | claude | bpf: Forbid sleeping in hash map for_each callbacks |
|  | CVE-2026-143368 | `d6c18cadfc6c` | claude | netfilter: nft_reject: prevent unbounded recursion in output hooks |
|  | CVE-2026-99860 | `6fb4e32f2ce3` | claude | inet: frags: prevent acceptance of partially authenticated reassembly |
|  | CVE-2026-99932 | `7cfdfdd65579` | claude | scsi: ufs: core: Remove completed-without-interrupt path in ufshcd_abort() |
|  | CVE-2026-99975 | `10463bcd4349` | claude | fbcon: Include font geometry in the rotated font cache |
|  | CVE-2026-98420 | `d7fd1f98607f` | claude | ksmbd: follow SMB2 session expiration semantics |
|  | CVE-2026-98420 | `b4bae7af1154` | claude | ksmbd: defer connection scavenging while session locks are busy |
|  | CVE-2026-98420 | `add8d7fb04ef` | claude | ksmbd: hold a connection reference for each session channel |
|  | CVE-2026-98420 | `dc6aa1ba8b7f` | claude | ksmbd: limit sessions on each connection |
|  | CVE-2026-98420 | `26534ef335e9` | claude | ksmbd: reclaim ended sessions on logoff and expiration |
|  | CVE-2026-139226 | `7bb943806ff6` | claude | kexec: do syscore_shutdown() in kernel_kexec |
|  | CVE-2026-139226 | `228e21764b38` | claude | Drivers: hv: Run VMBus kexec cleanup from syscore shutdown |
|  | CVE-2026-139296 | `af66bfd3c853` | claude | bpf: Optimize the free of inner map |
|  | CVE-2026-139296 | `f693030a187b` | claude | bpf: Keep values of a dead owner for sleepable programs |
|  | CVE-2026-139299 | `5bdd61e98da5` | claude | bpf: Free what map_free() unlinks for sleepable readers |
|  | CVE-2026-139304 | `3e6d7522af2c` | claude | bpf: Check the maps that sleepable callbacks use |
|  | CVE-2026-80670 | `5484b43a0ec8` | claude | perf tools: Use perf_env__get_cpu_topology() in machine__resolve() |
|  | CVE-2026-98924 | `3bc4e4410830` | claude | vfs: Remove unnecessary list_for_each_entry_safe() from evict_inodes() |
|  | CVE-2026-98924 | `7459c0218742` | claude | fs: avoid repeated scans in evict_inodes() |
|  | CVE-2026-139308 | `8e83d5359644` | claude | bpf: Fix stale offload->prog pointer after realloc |
|  | CVE-2026-139310 | `070a96b2a98f` | claude | bpf: Hold the socket in the sk_storage map iterator |
|  | CVE-2026-68085 | `1b0d946d6f08` | claude | Bluetooth: hci_uart: clear HCI_UART_SENDING when write_work is canceled |
|  | CVE-2026-99444 | `5c1c602463d5` | claude | power: supply: sbs-battery: disable polling before supply teardown |
|  | CVE-2026-138902 | `ca552e3140e7` | claude | ASoC: codecs: rt5682s: disable jack detection work on shutdown |
|  | CVE-2026-139047 | `a691c5498641` | claude | media: cx231xx-audio: drain wq_trigger before audio fini |
|  | CVE-2026-139321 | `c6dc0a288d4e` | claude | bpf: Forbid sleeping in bpf_find_vma() callbacks |
|  | CVE-2026-139323 | `ccb88db8dac8` | claude | bpf: Don't hand out a linked element as extra element |
|  | CVE-2026-139355 | `55bec1c440e6` | claude | RDMA/rxe: Make rxe_loopback match rxe_send behavior |
|  | CVE-2026-139355 | `19881618ffa4` | claude | RDMA/rxe: Hold netdev reference for transmit skbs |
|  | CVE-2026-139402 | `a80597900b8a` | claude | hisi_acc_vfio_pci: reject live migration on 64KB page with QM_HW_V3 hardware |
|  | CVE-2026-139452 | `f3607b6952ca` | claude | ALSA: hda: Stop unsol events and jack polling before codec unbind |
|  | CVE-2026-139452 | `7a78c18bffc6` | claude | ALSA: hda: Disable unsol event handling at error and shutdown paths |
|  | CVE-2026-139452 | `66530fbe5252` | claude | ALSA: hda: Stop unsol event and jack polling at hda-ext device removal, too |
|  | CVE-2026-139454 | `bcda00c78d07` | claude | cxl/port: Attach endpoints to a dport under the lock that pins it |
|  | CVE-2026-139461 | `5e3bc6b44c88` | claude | dma-direct: Restore arch_dma_alloc() for the DMA_ATTR_NO_KERNEL_MAPPING case |
|  | CVE-2026-139514 | `f2baf04a695d` | claude | dmaengine: ste_dma40: Fix memcpy channel parsing |
|  | CVE-2026-139515 | `ffd583a734dc` | claude | dmaengine: ste_dma40: Init hardware before registration |
|  | CVE-2026-139539 | `4c90b76e0198` | claude | md: Fix the null-ptr-deref of 'mddev->private' while submitting IO |
|  | CVE-2026-139575 | `1c5335a69026` | claude | RDMA/cxgb4: Do not allow userspace to write the status page |
|  | CVE-2026-23276 | `6f1a9140ecda` | claude | net: add xmit recursion limit to tunnel xmit functions |
|  | CVE-2026-23276 | `c38b8f5f791e` | claude | net: prevent NULL deref in ip[6]tunnel_xmit() |
|  | CVE-2026-23276 | `77facb35227c` | claude | net: increase IP_TUNNEL_RECURSION_LIMIT to 5 |
|  | CVE-2026-23276 | `5638504a2aa9` | claude | gtp: disable BH before calling udp_tunnel_xmit_skb() |
|  | CVE-2026-98853 | `006c8b834aed` | claude | net: gso: limit recursive IP-in-IP segmentation |
|  | CVE-2026-139165 | `a43e0718a4ab` | claude | ksmbd: avoid races between named-pipe operations |
|  | CVE-2026-143186 | `3921fb102d78` | claude | nsh: limit recursion in nsh_gso_segment() |
|  | CVE-2026-139673 | `be8869760223` | claude | drm/amdgpu: bounds check ATOM IIO table parsing |
|  | CVE-2026-139673 | `aee05c455ad3` | claude | drm/amdgpu/atom: bound the VBIOS date, part number, version and build getters |
|  | CVE-2026-139759 | `a48daf145fed` | claude | wifi: mac80211: don't send encap offload frames unencrypted |
|  | CVE-2026-139788 | `1f2c5183fc09` | claude | cipso: stop modifying live ip_options_rcu |
|  | CVE-2026-139787 | `b1d1f6b1ee03` | claude | nvme-tcp: fix use-after-free in nvme_tcp_free_ctrl() |
|  | CVE-2026-142796 | `088bfdc0d794` | claude | mm/slab: sample slab_state once in kmem_cache_destroy() |
|  | CVE-2026-142815 | `0977715850ac` | claude | smb/server: introduce struct ksmbd_transport_write |
|  | CVE-2026-142815 | `49f6a485868e` | claude | smb/server: use MSG_EOR for async interim response |
|  | CVE-2026-142815 | `c0632d2010ff` | claude | ksmbd: track delivery of queued TCP writes |
|  | CVE-2026-142815 | `146c3fc6540e` | claude | ksmbd: keep retry timeout clamp bounds constant |
|  | CVE-2026-142913 | `50f413b83b31` | claude | ALSA: pcm: Protect delay DMA sync against concurrent HW_FREE |
|  | CVE-2026-142913 | `d5096bb9beac` | claude | ALSA: pcm: Protect delay DMA sync in forward and rewind, too |
|  | CVE-2026-142926 | `96858e230843` | claude | md/raid5: give the io_unit slab caches per-array names |
|  | CVE-2026-142933 | `00f623647c33` | claude | wifi: mac80211: don't seed an S1G sta's last_rate |
|  | CVE-2026-143377 | `1cd28b5354ab` | claude | bpf: Drop percpu_counter from the htab element count |
|  | CVE-2026-143046 | `29f1005b8b4d` | claude | cifs: validate full SID length in security descriptors |
|  | CVE-2026-143046 | `a2dabe73ea05` | claude | smb: client: compare owner and group SIDs using their encoded lengths |
|  | CVE-2026-143441 | `a2d1c02c59f8` | claude | wifi: mt76: mt7915: publish wcid before MCU add commands |
|  | CVE-2026-143574 | `5367e14e92bb` | claude | ipvs: wait grace period before reusing destinations |
|  | CVE-2026-143702 | `98ff9cff0b94` | claude | bpf: Compare what a hook tells next to its prototype at tail calls |
|  | CVE-2026-139758 | `c8ddbe1e8c43` | claude | wifi: mac80211: drop encap offload frames with a tainted key |
|  | CVE-2026-146023 | `5584a17feee0` | claude | ipv6: do not wait for a running gc in ip6_dst_gc() |
|  | CVE-2026-146029 | `f0c21f107b22` | claude | xfrm: fix selector matching for IPv6 atomic fragments |
|  | CVE-2026-146252 | `62fd917f6d2d` | claude | Bluetooth: hci_serdev: stop write_work before closing the port |
|  | CVE-2026-146316 | `050604ae00f1` | claude | watchdog: dw_wdt: Stop ping worker on system suspend |
|  | CVE-2026-146335 | `5c9c3f479775` | claude | mmc: dw_mmc: drain bh_work on host removal |
|  | CVE-2026-146382 | `ae66bd41b86f` | claude | power: supply: core: fix use-after-free of supplier names |
|  | CVE-2026-156716 | `16e83007cdc8` | claude | cgroup/freezer: Add cgroup CGRP_FROZEN flag update helper |
|  | CVE-2026-156716 | `4e381a1ef59e` | claude | cgroup/freezer: check own tasks and descendants for the frozen state |
|  | CVE-2025-68781 | `41ca62e3e21e` | claude | usb: phy: fsl-usb: Fix use-after-free in delayed work during device removal |
|  | CVE-2026-98271 | `a5117e1eccac` | mainline | net: skbuff: do not leave stale header offsets after pskb_carve() |
|  | CVE-2024-58100 | `81f6d0530ba0` | claude | bpf: check changes_pkt_data property for extension programs |
|  | CVE-2024-58100 | `ac6542ad9275` | claude | bpf: fix null dereference when computing changes_pkt_data of prog w/o subprogs |
|  | CVE-2025-68768 | `006a5035b495` | claude | inet: frags: flush pending skbs in fqdir_pre_exit() |
|  | CVE-2025-68768 | `32594b098549` | claude | inet: frags: fix use-after-free caused by the fqdir_pre_exit() flush |
|  | CVE-2025-68768 | `b824476c56a1` | claude | inet: frags: invalidate queues before flushing them |
|  | CVE-2026-99191 | `8070ed578b6b` | claude | calipso: keep BIG TCP payload_len in calipso_skbuff_setattr() |
|  | CVE-2026-99676 | `7f8ceea0c580` | claude | refcount: provide ops for cases when object's memory can be reused |
|  | CVE-2026-99676 | `5b5d8f351dd9` | claude | net: restore refcount ordering for lockless socket access |
|  | CVE-2026-143299 | `e498eb93f961` | claude | virtio_ring: use shadow flags when detaching split descriptors |
|  | CVE-2026-143299 | `03f05c4eeb7b` | claude | virtio_ring: determine descriptor flags at one time |

### Needs a backport (85)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-157449 | `4dfaa1160683` | stable-queue | can: gs_usb: gs_can_start_xmit(): don't leak uninitialized memory over USB |
|  | CVE-2026-157716 | `7c7f57e5376f` | stable-queue | tun: clamp zero-copy copylen to remaining payload length |
|  | CVE-2026-157714 | `8781069abd89` | stable-queue | net/sched: protect indev name lookup with RCU |
|  | CVE-2026-161745 | `322fe17ee64e` | stable-queue | ipv6: rpl: unclone the skb before modifying the packet |
|  | CVE-2026-157797 | `a153469511b7` | stable-queue | mptcp: do not fallback while old data is in flight |
| does not build | CVE-2026-161611 | `3b82a2c42318` | stable-queue | Drivers: hv: vmbus: copy dynamic IDs before dropping the lock |
|  | CVE-2026-157699 | `603d50c9660e` | stable-queue | i2c: imx: unmap the DMA buffer when a transfer is terminated |
|  | CVE-2026-157799 | `7655122a008a` | stable-queue | mptcp: drop non-MP_JOIN cookie ACKs on PM listeners |
|  | CVE-2024-35961 | `c6e77aa9dd82` | mainline | net/mlx5: Register devlink first under devlink lock |
|  | CVE-2024-46678 | `2aeeef906d5a` | mainline | bonding: change ipsec_lock from spin lock to mutex |
|  | CVE-2025-38333 | `bb5eb8a5b222` | mainline | f2fs: fix to bail out in get_new_segment() |
|  | CVE-2025-40146 | `b86433721f46` | mainline | blk-mq: fix potential deadlock while nr_requests grown |
|  | CVE-2025-68178 | `5d726c4dbeed` | mainline | blk-cgroup: fix possible deadlock while configuring policy |
| does not build | CVE-2025-71225 | `2cc583653bbe` | mainline | md: suspend array while updating raid_disks via sysfs |
|  | CVE-2026-45858 | `1bf6974822d1` | mainline | ext4: don't zero the entire extent if EXT4_EXT_DATA_PARTIAL_VALID1 |
|  | CVE-2026-45892 | `6d882ea3b093` | mainline | ext4: drop extent cache after doing PARTIAL_VALID1 zeroout |
|  | CVE-2026-46054 | `82544d36b172` | mainline | selinux: fix overlayfs mmap() and mprotect() access checks |
|  | CVE-2026-64026 | `d2bc90cf6c75` | mainline | rxrpc: Fix DATA decrypt vs splice() by copying data to buffer in recvmsg |
|  | CVE-2026-53185 | `732fd9f0b9c1` | mainline | zram: fix use-after-free in zram_bvec_write_partial() |
|  | CVE-2026-74337 | `89edbdfc5d03` | mainline | bpf: Fix NMI/tracepoint re-entry deadlock on lru locks |
|  | CVE-2026-74314 | `a3a81d247651` | mainline | bpf: Cancel special fields on map value recycle |
|  | CVE-2026-68086 | `044925f9b565` | mainline | mm: fs: remove filemap_nr_thps*() functions and their users |
|  | CVE-2026-90401 | `3fe5b7c9fb72` | mainline | md: remove REQ_NOWAIT support from raid1/10/456 |
| does not build | CVE-2026-90129 | `7e17eef04600` | mainline | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-143397 | `37dce65a0b43` | mainline | 9p: use fc->net_ns for network namespace in RDMA and socket transports |
|  | CVE-2026-98996 | `6857e209015f` | mainline | fs: don't silently unmount busy mounts |
|  | CVE-2026-138944 | `953439251b59` | mainline | media: venus: Fix iova allocation from restrict region |
|  | CVE-2026-98789 | `fbd97dd1d3ce` | mainline | bpf: Fix objects stuck in free_by_rcu_ttrace |
|  | CVE-2026-161743 | `06e0d3b89da1` | mainline | kprobes: Make optprobe optimizer multi-generational and asynchronous |
|  | CVE-2026-99360 | `14996e662f3b` | mainline | NFSD: Set nn->cld_net before registering the cld pipe — Stable dropped 14996e662f3b from queue-6.1 (stable-queue 0cbd07b12ed5, 2026-11-21): before 6.12 nfsd4_cld_register_net() returns the dentry and the caller stores it after pipefs_sb_lock is dropped, so setting nn->cld_net first lets a concurrent rpc_pipefs mount race with init and ends in a use-after-free. 6.1 keeps that return value, so the cve/ backport from #380 had the same problem. |
|  | CVE-2026-99369 | `bbfa823f624d` | mainline | NFSD: Destroy a recalled delegation the client does not hold |
|  | CVE-2026-157698 | `18e03721933c` | mainline | netfilter: disable br_netfilter in user namespaces |
|  | CVE-2026-139311 | `bd897919e4dc` | mainline | bpf: Link the first element after its storage is published |
|  | CVE-2026-142814 | `14ad1f21fbf0` | mainline | ksmbd: retry break notifications on another connection |
|  | CVE-2026-157517 | `d09532134922` | mainline | perf: Fix perf_remove_from_context() event scheduling |
|  | CVE-2026-142936 | `e21a6f39aa6d` | mainline | quota: initialize dquot cache before mounting rootfs |
|  | CVE-2026-99874 | `90d91a192751` | mainline | drm/amdkfd: Validate the control stack of a restored queue |
|  | CVE-2026-161623 | `23d96de472f7` | mainline | net: stmmac: re-apply taprio offload in __stmmac_open() and stmmac_resume() |
|  | CVE-2026-139795 | `684603842b78` | mainline | net: mana: Add support to process throttled EQEs |
|  | CVE-2026-143220 | `908561cc4b4d` | mainline | net/mlx5: Use only loaded devices for PTP clock operations |
|  | CVE-2026-161666 | `45e28b01e4d0` | mainline | Bluetooth: hci_qca: Don't use the serdev port after a failed reopen |
|  | CVE-2026-143208 | `5b310ae1eff7` | mainline | net/mlx5e: Fix ipsec core device access during profile changes |
|  | CVE-2026-143109 | `32e564e222b7` | mainline | dcache: let umount find a disconnected ex-mountpoint |
|  | CVE-2026-161687 | `f8ea398448ce` | mainline | smb: client: let umount -f stop waiting for reconnects on hard mounts |
|  | CVE-2026-157822 | `56abe5c17b4d` | mainline | Bluetooth: hci_conn: Refuse new connections once HCI_UP is cleared |
|  | CVE-2026-161659 | `1ea7a0946b9e` | mainline | Bluetooth: hci_sync: Disable connection works before draining |
|  | CVE-2026-161665 | `ee43bade37c4` | mainline | Bluetooth: hci_serdev: serialize flush with transmit work |
|  | CVE-2026-143784 | `5beb86f98c3d` | mainline | Bluetooth: L2CAP: return LE credits from recvmsg under the conn lock |
| does not build | CVE-2026-157498 | `7d7c94601664` | mainline | ext4: fix discard work use-after-free on failed mount |
|  | CVE-2026-161698 | `018e3bf95e63` | mainline | usb: gadget: u_ether: Fix NULL pointer deref in debug logging |
|  | CVE-2026-157441 | `0778833b9602` | mainline | ionic: limit TSO segments to the minimum Tx ring size |
|  | CVE-2026-157410 | `a3a1dbaf7460` | mainline | gpiolib: cdev: don't sleep in the SRCU read section in read() |
|  | CVE-2026-157428 | `f38b29f3e677` | mainline | scsi: ufs: core: Disable exception work before removing hwmon |
|  | CVE-2026-157817 | `19b83abcff62` | mainline | virtiofs: fix forget leak on submount unmount |
|  | CVE-2026-146267 | `3258f5edc094` | mainline | smb: smbdirect: introduce smbdirect_connection_invalidate_rkey() and its logic |
|  | CVE-2026-146249 | `512bf5c2e57d` | mainline | drm/amdgpu: switch vm->tlb_seq to dma_fence_chain handling v4 |
|  | CVE-2026-157483 | `c0c1d820ec64` | mainline | btrfs: fix loss of fsynced file after link into new dir and unlink |
|  | CVE-2026-161608 | `dd909128b1cd` | mainline | fsverity: Hold inode lock while building the Merkle tree |
|  | CVE-2026-146244 | `49bb2f84fec0` | mainline | kprobes: Cool optprobe when dequeuing from optimizing_list |
|  | CVE-2026-161616 | `60d7b31ffca3` | mainline | kprobes: Fix reuse_unused_kprobe() and unoptimization when disarmed |
|  | CVE-2026-157740 | `8bf94d7d3979` | mainline | intel: Copy the exact length of XSk packets to skbs |
|  | CVE-2026-157795 | `2bf5f1f400fa` | mainline | mptcp: don't resend data acked without MPTCP opts |
| does not build | CVE-2026-157798 | `7ec9d7df2f8c` | mainline | mptcp: start close timeout on initial sf shutdown |
|  | CVE-2026-157796 | `95c616c962fb` | mainline | mptcp: stop resending data to a peer that fell back |
|  | CVE-2026-157733 | `fd2bb2e50a06` | mainline | kernfs: don't take a failed id allocation for a wrap |
|  | CVE-2026-157732 | `3bbf289036b5` | mainline | fs/ntfs3: fix double ni_unlock() in ntfs_readdir() |
|  | CVE-2026-157728 | `db29e94eb113` | mainline | tracing: Fix double free of event probe data on registration failure |
|  | CVE-2026-157713 | `11c49aab6956` | mainline | vlan: Inherit rx_uses_md_dst in the MACsec offload ops |
|  | CVE-2026-157707 | `484e57d2728c` | mainline | tcp: fix divide by zero in tcp_rcvbuf_grow() |
|  | CVE-2025-39981 | `302a1f674c00` | mainline | Bluetooth: MGMT: Fix possible UAFs |
|  | CVE-2025-68304 | `79a2d4678ba9` | mainline | Bluetooth: hci_core: lookup hci_conn on RX path on protocol side |
|  | CVE-2025-22113 | `ce2f26e73783` | mainline | ext4: avoid journaling sb update on error if journal is destroying |
|  | CVE-2025-37776 | `18b4fac5ef17` | mainline | ksmbd: fix use-after-free in smb_break_all_levII_oplock() |
|  | CVE-2026-98901 | `5015191096db` | mainline | ksmbd: fix lease break and ack state handling |
|  | CVE-2026-98107 | `56c2b5831d39` | mainline | Bluetooth: L2CAP: fix out-of-bounds write in l2cap_ecred_connect |
|  | CVE-2026-98329 | `e14bf37bb2b3` | mainline | wifi: mac80211: don't allow injecting frames wider than the chanctx |
|  | CVE-2026-98800 | `0fb5751a6e41` | mainline | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
|  | CVE-2024-56591 | `2b0f2fc9ed62` | mainline | Bluetooth: hci_conn: Use disable_delayed_work_sync |
| does not build | CVE-2026-23240 | `7bb09315f93d` | mainline | tls: Fix race condition in tls_sw_cancel_work_tx() |
| does not build | CVE-2026-64112 | `9fc75b71fdd3` | mainline | rbd: eliminate a race in lock_dwork draining on unmap |
|  | CVE-2026-98803 | `88095728511e` | mainline | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-98289 | `4a4263dfeaba` | mainline | af_unix: Unify scc_index when finalising SCC in __unix_walk_scc(). |
|  | CVE-2026-98288 | `15989abd74f1` | mainline | net: stmmac: fix TSO header length truncation |
|  | CVE-2024-58241 | `989fa5171f00` | mainline | Bluetooth: hci_core: Disable works on hci_unregister_dev |
|  | CVE-2026-98295 | `d236517c264e` | mainline | Bluetooth: coredump: Quiesce dump work on unregister |

### Needs a backport, low priority (no Armbian config builds the code) (34)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-156723 | `a026947e08d6` | stable-queue | thunderbolt: Return -ETIMEDOUT if XDomain peer returns ERROR_NOT_READY |
|  | CVE-2026-157715 | `c4d02c5edb12` | stable-queue | net: bgmac: fix RX frame length check |
|  | CVE-2025-38311 | `120f28a6f314` | mainline | iavf: get rid of the crit lock |
|  | CVE-2025-71315 | `02e2681ffe1a` | mainline | drm/vkms: Convert to DRM's vblank timer |
|  | CVE-2026-45981 | `f65c75b0b9b5` | mainline | s390/cio: Fix device lifecycle handling in css_alloc_subchannel() |
|  | CVE-2026-43173 | `594163ea88a0` | mainline | net: ethernet: xscale: Check for PTP support properly |
|  | CVE-2026-72469 | `af9b65b29af3` | mainline | xprtrdma: Fix ep kref imbalance on ADDR_CHANGE — Stable dropped af9b65b29af3 from queue-6.1 on 2026-12-12 at the submitter's request: 6.1 still handles RDMA_CM_EVENT_DEVICE_REMOVAL inside rpcrdma_cm_event_handler() (no 3f4eb9ff9234), so an ADDR_CHANGE after ESTABLISHED sets re_connect_status to -ENODEV without a put, a later DEVICE_REMOVAL skips its put too, the ESTABLISHED reference leaks and device removal blocks. The cve/ backport has the same shape. Redo only with 3f4eb9ff9234 as its own commit. |
|  | CVE-2026-68447 | `426ffae6ecc7` | mainline | drm/amdkfd: clamp v9 CRIU control stack checkpoint copy to BO size |
| does not build | CVE-2026-93072 | `616dd89d81ad` | mainline | irqchip/renesas-irqc: Fix generic interrupt chip leak on remove |
| does not build | CVE-2026-90098 | `b62793a7baee` | mainline | net: sparx5: fix sleep in atomic context in MAC table access |
|  | CVE-2026-139069 | `f9b33ec40420` | mainline | media: sunxi-cir: Ensure no more interrupts can occur before free |
|  | CVE-2026-99495 | `5e9b339f3232` | mainline | s390/zcrypt: Fix and improve zcrypt reply message verification checks |
|  | CVE-2026-99493 | `7b88e8b6d714` | mainline | s390/zcrypt: Guard domain index uses against speculative bypass |
|  | CVE-2026-138841 | `18e3e9798267` | mainline | mailbox: mtk-cmdq: Fix runtime PM leak in cmdq_mbox_flush() |
|  | CVE-2026-99973 | `ed1d71e41c7b` | mainline | PCI: qcom-ep: Deinitialize endpoint on remove |
|  | CVE-2026-139239 | `95811c873d1b` | mainline | ibmveth: do not close twice after a failed reopen |
|  | CVE-2026-142898 | `c9b95adc755f` | mainline | ibmveth: step past bad RX correlators instead of spinning or oopsing |
|  | CVE-2026-139237 | `fd052c6823b3` | mainline | ibmveth: release the pool kobjects when probe fails |
|  | CVE-2026-139235 | `9486c89a8e15` | mainline | ibmveth: check headers in the RX large send and checksum helpers |
|  | CVE-2026-139134 | `d2bfe74a8fe2` | mainline | net: mctp: free reassembly head skb when key_add fails on SOM |
|  | CVE-2026-99823 | `cf27412f19c9` | mainline | x86/bugs: Mitigate TSA on AMD Zen5 |
|  | CVE-2026-143206 | `0d09de8e4f11` | mainline | net/mlx5e: Block E-Switch mode changes during IPsec state creation |
|  | CVE-2026-143641 | `12a321af56c4` | mainline | drm/vc4: Complete async page flips from an ordered workqueue |
| does not build | CVE-2026-157353 | `814360eb865c` | mainline | usb: mtu3: Prevent dr_work rearm during teardown |
|  | CVE-2026-157820 | `28b1f55cba43` | mainline | misc: fastrpc: fix context leak and hang on signal-interrupted invoke |
|  | CVE-2026-157821 | `367972113065` | mainline | misc: fastrpc: fix init ordering race in rpmsg probe |
| does not build | CVE-2026-161667 | `b3aebfc62ab0` | mainline | memstick: rtsx_usb_ms: disable poll_card work on removal |
|  | CVE-2026-157777 | `e8a4c8ce53b5` | mainline | drm/amdkfd: reject KFD fd inherited across execve |
|  | CVE-2026-157782 | `5b788a0410e5` | mainline | drm/amd/display: Bound the DMCUB tracebuffer debugfs by its window |
|  | CVE-2026-31493 | `ef3b06742c8a` | mainline | RDMA/efa: Fix use of completion ctx after free |
|  | CVE-2026-97992 | `62be4e3e5f5f` | mainline | vhost-vdpa: protect config_ctx from being freed under the config callback |
|  | CVE-2026-68152 | `ea20c44935d6` | mainline | amt: fix use-after-free in AMT delayed works |
| does not build | CVE-2026-74725 | `ec680ea4ba1b` | mainline | enic: fix tx_hang_reset use-after-free on device removal |
|  | CVE-2026-89797 | `75b1e88d3425` | mainline | power: supply: ab8500_fg: fix use-after-free on remove |

### cve/ backport does not apply on this base (60)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2025-39981 | `302a1f674c00` | stable-list | Bluetooth: MGMT: Fix possible UAFs |
|  | CVE-2025-39981 | `e8785404de06` | claude | Bluetooth: MGMT: fix crash in set_mesh_sync and |
|  | CVE-2025-39981 | `1b9c17fd0a7f` | claude | Bluetooth: MGMT: Fix memory leak in set_ssp_complete |
|  | CVE-2025-39981 | `17f89341cb42` | claude | Bluetooth: MGMT: Fix list corruption and UAF in command |
|  | CVE-2025-39981 | `5f5fa4cd35f7` | claude | Bluetooth: MGMT: Fix dangling pointer on |
|  | CVE-2025-68304 | `79a2d4678ba9` | stable-list | Bluetooth: hci_core: lookup hci_conn on RX path on protocol side |
|  | CVE-2025-22113 | `5a02a6204ca3` | claude | ext4: define ext4_journal_destroy wrapper |
|  | CVE-2025-22113 | `ce2f26e73783` | claude | ext4: avoid journaling sb update on error if journal is destroying |
|  | CVE-2025-37776 | `d1c189c6cb8b` | claude | ksmbd: use rwsem instead of rwlock for lease break |
|  | CVE-2025-37776 | `18b4fac5ef17` | claude | ksmbd: fix use-after-free in smb_break_all_levII_oplock() |
|  | CVE-2026-31493 | `ef3b06742c8a` | claude | RDMA/efa: Fix use of completion ctx after free |
|  | CVE-2026-98901 | `5015191096db` | claude | ksmbd: fix lease break and ack state handling |
|  | CVE-2026-90119 | `d736eba9c453` | claude | ALSA: ice1712: Fix the card leak at probe error with the auto-cleanup |
|  | CVE-2026-90119 | `e6229c0402ea` | claude | ALSA: ice1712: Fix the error handling via auto-cleanup at |
|  | CVE-2026-98107 | `56c2b5831d39` | claude | Bluetooth: L2CAP: fix out-of-bounds write in l2cap_ecred_connect |
|  | CVE-2026-97992 | `62be4e3e5f5f` | claude | vhost-vdpa: protect config_ctx from being freed under the config callback |
|  | CVE-2026-98329 | `—` | claude | wifi: cfg80211: expose nl80211_chan_width_to_mhz for wide sharing |
|  | CVE-2026-98329 | `—` | claude | wifi: cfg80211: expose cfg80211_chandef_get_width() |
|  | CVE-2026-98329 | `e14bf37bb2b3` | claude | wifi: mac80211: don't allow injecting frames wider than the chanctx |
|  | CVE-2026-98180 | `01c8d1f385f7` | claude | drm/msm: RCU-free the scheduler-containing ring and VM objects |
|  | CVE-2026-98180 | `ecec875a6c33` | claude | dma-fence: Add helpers for accessing driver and timeline name |
|  | CVE-2026-98180 | `68ff0e07f9b3` | claude | sync_file: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `5cc809d62b8c` | claude | drm/i915: Use dma-fence driver and timeline name helpers |
|  | CVE-2026-98180 | `ad10976d6cf0` | claude | sync_file: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `4d2f8bc628ce` | claude | drm/i915: Protect access to driver and timeline name |
|  | CVE-2026-98180 | `506aa8b02a8d` | claude | dma-fence: Add safe access helpers and document the rules |
|  | CVE-2026-98180 | `033559473dd3` | claude | dma-fence: Fix safe access wrapper to call timeline name |
|  | CVE-2026-98800 | `0fb5751a6e41` | claude | bpf: Wait for an RCU tasks grace period before freeing trampoline progs |
|  | CVE-2026-98975 | `d84d6c1a7f1e` | claude | xfs: stop exchanging reflink flags when exchanging mappings — the code fixed by f0bc4d134b46 was in v6.1.0, but stable removed it with 77ffc1b10f1c (backport of c4f79502c168): fs/xfs has no "Do we have to swap reflink" block and no tip_flags2, and xfs_bmap_util.c:1794 compares xfs_is_reflink_inode() of both inodes; the other half (xfs_exchmaps.c, 966ceafc7a43) does not exist in 6.1 |
|  | CVE-2026-90237 | `6031487d4e27` | claude | netfilter: nf_conntrack_helper: dynamically allocate struct nf_conntrack_helper |
|  | CVE-2026-90237 | `fe97fd540a03` | claude | netfilter: nf_conntrack_pptp: move GRE specific cleanup to GRE tracker |
|  | CVE-2026-90237 | `ac46f3f35b6e` | claude | netfilter: nf_conntrack_helper: add refcounting from datapath |
|  | CVE-2026-90237 | `3679da4ad8be` | claude | netfilter: nft_ct: move custom expectation support to helper |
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
| does not build | CVE-2026-23240 | `7bb09315f93d` | claude | tls: Fix race condition in tls_sw_cancel_work_tx() |
| does not build | CVE-2026-64112 | `9fc75b71fdd3` | claude | rbd: eliminate a race in lock_dwork draining on unmap |
|  | CVE-2026-68152 | `ea20c44935d6` | claude | amt: fix use-after-free in AMT delayed works |
| does not build | CVE-2026-74725 | `ec680ea4ba1b` | claude | enic: fix tx_hang_reset use-after-free on device removal |
| does not build | CVE-2026-89797 | `75b1e88d3425` | claude | power: supply: ab8500_fg: fix use-after-free on remove |
|  | CVE-2026-90129 | `—` | claude | virtio_balloon: factor out virtballoon_quiesce() |
|  | CVE-2026-90129 | `7e17eef04600` | claude | virtio_balloon: quiesce balloon work before device shutdown |
|  | CVE-2026-98803 | `88095728511e` | claude | net: stmmac: fix rx Scatter-Gather support |
|  | CVE-2026-98289 | `4a4263dfeaba` | claude | af_unix: Unify scc_index when finalising SCC in __unix_walk_scc(). |
|  | CVE-2026-98288 | `15989abd74f1` | claude | net: stmmac: fix TSO header length truncation |
| does not build | CVE-2024-58241 | `989fa5171f00` | claude | Bluetooth: hci_core: Disable works on hci_unregister_dev |
| does not build | CVE-2026-98295 | `d236517c264e` | claude | Bluetooth: coredump: Quiesce dump work on unregister |

### Not affected per work package (needs review) (9)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2024-35843 | `def054b01a86` | mainline | iommu/vt-d: Use device rbtree in iopf reporting path |
|  | CVE-2024-46698 | `b49420d6a1ae` | mainline | video/aperture: optionally match the device in sysfb_disable() |
|  | CVE-2025-38372 | `2c6b640ea08b` | mainline | RDMA/mlx5: Fix unsafe xarray access in implicit ODP handling |
|  | CVE-2025-38373 | `2ed25aa7f771` | mainline | IB/mlx5: Fix potential deadlock in MR deregistration |
| does not build | CVE-2026-97515 | `1effa3adfe53` | mainline | i3c: master: svc: Prevent IRQ storm from false SLVSTART on NPCM845 |
|  | CVE-2026-89862 | `0fb52cc63246` | mainline | scsi: qla2xxx: Fix BSG job leak on validate flash image error path |
|  | CVE-2026-98085 | `387b1baefbb7` | mainline | bpf: backtrack_insn(): Handle ld_{abs,ind} subprog exit edge |
|  | CVE-2026-139636 | `48c72318ef1e` | mainline | HID: Intel-thc-hid: Intel-quicki2c: Use hid_safe_input_report() |
|  | CVE-2026-139606 | `939bb6270ee3` | mainline | bpf: Leave out the hidden exit edge of a subprogram without an exit |

### Not affected (reviewed) (174)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2026-156733 | `e214556a001a` | stable-queue | usb: xhci: Fix ep0 maxpacket update on enabled slots — fixes xhci_check_ep0_maxpacket() from e34900f46cd6, not in 6.1; 6.1 still uses xhci_check_maxpacket() from xhci_urb_enqueue() and xhci_endpoint_reset() returns early for ep0 |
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
|  | CVE-2024-50282 | `4d75b9468021` | mainline | drm/amdgpu: add missing size check in amdgpu_debugfs_gprwave_read() — amdgpu_debugfs_gprwave_read() is not in 6.1 (it came with 553f973a0d7b in v6.5); the older amdgpu_debugfs_gpr_read() already rejects size > 4096 (amdgpu_debugfs.c:1004) |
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
| does not build | CVE-2026-72434 | `4a597a87e2e2` | mainline | netfilter: ipset: make sure gc is properly stopped — 6.1 cancel_delayed_work_sync() holds PENDING; the self-requeue in gc fails, so gc cannot run after cancel. |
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
|  | CVE-2026-142928 | `364e520095b2` | mainline | crypto: rsassa-pkcs1 - reject undersized keys when verifying — crypto/rsassa-pkcs1.c (sig_alg backend, 1e562deacecc) is not in 6.1; rsa-pkcs1pad.c allocates key_size + digest_size with digest_size >= 1, so the leading-zero advance stays in the buffer |
|  | CVE-2026-142947 | `b25af6afd2f2` | mainline | cxl/core: Skip einj_inject creation when devm_add_action_or_reset() fails — the fix touches cxl_debugfs_create_dport_dir() and the einj_inject file, neither of which exists in 6.1 (no occurrence in drivers/cxl) |
|  | CVE-2026-98508 | `846b3c64fe3e` | mainline | drm/virtio: fix NULL pointer dereference on fence allocation failure — fix already in patch set 0110 (6.1.y 1/2 adds the !out_fence check) |
|  | CVE-2026-98551 | `24b620729e53` | mainline | perf/core: Fill branch entries with a single assignment — 6.1 has no arm64 BRBE driver; x86 never writes new_type or priv. |
|  | CVE-2026-98820 | `ab6c756f28c7` | mainline | blk-mq: set RQF_USE_SCHED when the operation is known — 6.1 has no RQF_USE_SCHED (dd6216bb16e8); cached-request paths check op_is_flush(). |
|  | CVE-2026-98939 | `e3ee38c1bc0b` | mainline | x86/mm: Drop unnecessary PMD page copy when freeing — Fixes d5d8b8662e6e is absent; set_memory.c takes no init_mm mmap lock. |
|  | CVE-2026-98719 | `8abbc76120a7` | mainline | KVM: SEV: Nullify "have run CPUs" mask pointer when freeing it — have_run_cpus does not exist in 6.1; SEV uses wbinvd_on_all_cpus(). |
|  | CVE-2026-98839 | `39495ef5d6f8` | mainline | vt: selection: Fix unsigned underflow and slab-out-of-bounds read in paste_selection() — The loop recomputes count under the lock; 80fa7a033785 is not in 6.1. |
|  | CVE-2026-98983 | `0b6f31a3c0b1` | mainline | unshare: don't drop active namespace references that were never taken — 6.1 has no active namespace references (no nscommon.c, ns_ref_active); put_nsproxy() is a plain count |
|  | CVE-2026-145952 | `dbde656f2f7a` | mainline | NFSv4/flexfiles: Hold a device node reference for layoutstats encoding — mirror_ds is set once (cmpxchg from NULL) and put only in ff_layout_free_mirror(); the layoutstats mirror ref pins it; the CHANGE re-point (d599d14a2d73) is not in this series |
|  | CVE-2026-99093 | `2fb552b0bee7` | mainline | mm: don't schedule deferred kernel page table freeing while booting — pagetable_free_kernel() and deferred kernel page-table freeing do not exist in 6.1. |
|  | CVE-2026-139403 | `e1d2d60b1f50` | mainline | hisi_acc_vfio_pci: fix NULL dereference in reset_prepare on PF passthrough — hisi_acc_vf_err_handlers in 6.1 has only reset_done and error_detected; hisi_acc_vf_pci_reset_prepare() and set_reset_flag are not there (they came with a22099ed7936), and the reset_done path checks mig_ops first, so the crash path does not exist |
|  | CVE-2026-99570 | `e74476ad8162` | mainline | f2fs: fix to invalidate curseg if change_curseg() fails — change_curseg() returns void in 6.1; error paths (245930617c9b) not in 6.1 |
|  | CVE-2026-99151 | `55a67aa89342` | mainline | drm/amd/display: Fix NULL sink dereference in USB4 bandwidth functions — 8fa813b7fd1e brings the bug; 6.1 lacks it and the USB4 bandwidth code. |
|  | CVE-2026-157687 | `689dfffc33af` | mainline | arm64: dts: qcom: agatti: Make the ADSP remote heap no-map — agatti/qcm2290 dtsi and the adsp-rpc-remote-heap node of 3fbf3b85bf86 are not in 6.1 |
|  | CVE-2026-145909 | `9bd8ee0c1614` | mainline | smb: client: don't replay handle reopens inside SMB2_open() — SMB2_open() replay (replay_again, smb2_should_replay) and cifs_reopen_file_retry are not in 6.1; 4f1fffa23769, 79520587fe42 and 69c3c023af25 are not backported |
|  | CVE-2026-145970 | `1eaa31fa4112` | mainline | x86/rust: use `-Zindirect-branch-cs-prefix` for RETPOLINE builds — 6.1 passes no indirect-branch flag to rustc (KBUILD_RUSTFLAGS), so there are no thunk call sites to prefix |
|  | CVE-2026-143494 | `56ce4ed6316c` | mainline | tracing: Ignore .function on the function trace event — the .function suffix in parse_pred() and FILTER_PRED_FN_FUNCTION come with e6745a4da964 (v6.2), not in 6.1 |
|  | CVE-2026-146085 | `858187069c79` | mainline | mm/hugetlb: charge the copy made at fork to the parent — c2deb1356d82 (hugetlb folio charged to the memcg) is not in 6.1; mem_cgroup_charge_hugetlb() does not exist |
|  | CVE-2026-146372 | `5a3d7fad06b5` | mainline | net: dpaa2-eth: recycle the UMEM frame on XDP_PASS in zero-copy — dpaa2-xsk.c and AF_XDP zero-copy (48276c08cf5d, v6.2) are not in 6.1; the 6.1 RX path recycles the buffer after XDP_PASS |
|  | CVE-2026-157671 | `c9852b827150` | mainline | net/mlx5e: Drain pending hardware event work before freeing IPsec SA — mlx5e_ipsec_event and the per-event work and ASO of 8c582ddfbb47 (packet offload, v6.2) are not in 6.1; 6.1 has crypto offload only |
|  | CVE-2026-146317 | `62d7bde5363b` | mainline | watchdog: aspeed: bound the pretimeout before scaling it — aspeed_wdt.c in 6.1 has no pretimeout support: no aspeed_wdt_set_pretimeout(), no .set_pretimeout in the ops and no WDIOF_PRETIMEOUT |
|  | CVE-2026-157693 | `97c9a31b39c2` | mainline | io_uring/sqpoll: report an RCU Tasks quiescent state from the SQPOLL loop — the whole fix 97c9a31b39c2, rcu_tasks_qs(current, false) with its comment at the start of the io_sq_thread() loop, is already in 6.1 stable (io_uring/sqpoll.c:268-272), line for line |
|  | CVE-2026-98975 | `d84d6c1a7f1e` | mainline | xfs: stop exchanging reflink flags when exchanging mappings — the code fixed by f0bc4d134b46 was in v6.1.0, but stable removed it with 77ffc1b10f1c (backport of c4f79502c168): fs/xfs has no "Do we have to swap reflink" block and no tip_flags2, and xfs_bmap_util.c:1794 compares xfs_is_reflink_inode() of both inodes; the other half (xfs_exchmaps.c, 966ceafc7a43) does not exist in 6.1 |

### Not affected per CVE record (stable queued the fix) (3)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
| does not build | CVE-2026-139084 | `a69dd52612ea` | stable-queue | Bluetooth: 6lowpan: use l2cap_chan_close_unlocked() |
|  | CVE-2026-139083 | `df5175dfcf48` | stable-queue | Bluetooth: 6lowpan: avoid concurrent peer_del() in bt_6lowpan_disconnect |
|  | CVE-2024-49947 | `49d14b54a527` | stable-queue | net: test for not too small csum_start in virtio_net_hdr_to_skb() |

### cve/ backport of a fix stable dropped from this series (22)

| CVE | Upstream | Backport | Dropped from the stable queue |
|---|---|---|---|
| CVE-2025-39981 | `302a1f674c00` | cve/CVE-2025-39981/6.1 | 2026-10-29T02:50:23Z bluetooth-mgmt-fix-possible-uafs.patch (stable-queue 0acd947faf6a) |
| CVE-2025-39981 | `e8785404de06` | cve/CVE-2025-39981/6.1 | 2026-10-29T02:50:23Z bluetooth-mgmt-fix-crash-in-set_mesh_sync-and-set_me.patch (stable-queue 0acd947faf6a) |
| CVE-2025-39981 | `17f89341cb42` | cve/CVE-2025-39981/6.1 | 2026-10-29T02:50:23Z bluetooth-mgmt-fix-list-corruption-and-uaf-in-comman.patch (stable-queue 0acd947faf6a) |
| CVE-2025-39981 | `5f5fa4cd35f7` | cve/CVE-2025-39981/6.1 | 2026-10-29T02:50:23Z bluetooth-mgmt-fix-dangling-pointer-on-mgmt_add_adv_.patch (stable-queue 0acd947faf6a) |
| CVE-2024-39508 | `8a565304927f` | cve/CVE-2024-39508/6.1 | 2026-10-28T14:15:57Z io_uring-io-wq-use-set_bit-and-test_bit-at-worker-fl.patch (stable-queue 64a8f53830f9) |
| CVE-2025-39746 | `c256a94d1b1b` | cve/CVE-2025-39746/6.1 | 2026-10-19T16:33:41Z wifi-ath10k-shutdown-driver-when-hardware-is-unrelia.patch (stable-queue 51d3b71c66d0) |
| CVE-2025-38716 | `736a0516a162` | cve/CVE-2025-38716/6.1 | 2026-10-28T18:44:09Z hfs-fix-general-protection-fault-in-hfs_find_init.patch (stable-queue 2655fc7c09b7) |
| CVE-2025-40355 | `c7fbb8218b4a` | cve/CVE-2025-40355/6.1 | 2026-10-19T16:33:41Z sysfs-check-visibility-before-changing-group-attribu.patch (stable-queue 51d3b71c66d0) |
| CVE-2026-31777 | `277c6960d4dd` | cve/CVE-2026-31777/6.1 | 2026-10-18T15:17:50Z alsa-ctxfi-check-the-error-for-index-mapping.patch (stable-queue b3dc4748bda1) |
| CVE-2026-89722 | `dc76258d0132` | cve/CVE-2026-89722/6.1 | 2026-09-04T14:11:13Z pci-sysfs-fix-out-of-bounds-read-in-pci_write_legacy_io.patch (stable-queue b2feebaf73df) |
| CVE-2026-92499 | `bc4b7b0414c3` | cve/CVE-2026-92499/6.1 | 2026-09-11T14:21:14Z ext4-validate-readdir-offset-before-accessing-dirent.patch (stable-queue 051d07d2d72e) |
| CVE-2026-80556 | `c125ee35a49a` | cve/CVE-2026-80556/6.1 | 2026-10-19T16:33:41Z mmc-atmel-mci-fix-use-after-free-in-atmci_remove-due.patch (stable-queue 51d3b71c66d0) |
| CVE-2026-97965 | `be83178bfc44` | cve/CVE-2026-97965/6.1 | 2026-10-01T11:28:10Z vxlan-initialize-_md-in-vxlan_xmit_one.patch (stable-queue 11c18f4809bf) |
| CVE-2026-98737 | `8ed67535fdff` | cve/CVE-2026-98737/6.1 | 2026-10-15T00:02:01Z bluetooth-hci_sync-fix-inquiry-cache-use-after-free.patch (stable-queue e0bd4523e936) |
| CVE-2026-53132 | `059b7dbd20a6` | cve/CVE-2026-53132/6.1 | 2026-10-19T16:33:41Z vsock-virtio-fix-potential-unbounded-skb-queue.patch (stable-queue 51d3b71c66d0) |
| CVE-2026-80670 | `5484b43a0ec8` | cve/CVE-2026-80670/6.1 | 2026-10-19T16:33:41Z perf-tools-use-perf_env__get_cpu_topology-in-machine.patch (stable-queue 51d3b71c66d0) |
| CVE-2026-98924 | `7459c0218742` | cve/CVE-2026-98924/6.1 | 2026-10-03T01:29:30Z fs-avoid-repeated-scans-in-evict_inodes.patch (stable-queue 33b7fa26a38a) |
| CVE-2026-139514 | `f2baf04a695d` | cve/CVE-2026-139514/6.1 | 2026-11-20T02:04:52Z dmaengine-ste_dma40-fix-memcpy-channel-parsing.patch (stable-queue bc3c70fb4cca) |
| CVE-2026-23276 | `6f1a9140ecda` | cve/CVE-2026-23276/6.1 | 2026-10-24T14:21:52Z net-add-xmit-recursion-limit-to-tunnel-xmit-function.patch (stable-queue 748fbe08cf39) |
| CVE-2026-146335 | `5c9c3f479775` | cve/CVE-2026-146335/6.1 | 2026-12-16T13:24:53Z mmc-dw_mmc-drain-bh_work-on-host-removal.patch (stable-queue baa02fe1af99) |
| CVE-2025-68781 | `41ca62e3e21e` | cve/CVE-2025-68781/6.1 | 2026-10-20T15:18:49Z usb-phy-fsl-usb-fix-use-after-free-in-delayed-work-d.patch (stable-queue aa6e89257f30) |
| CVE-2026-143299 | `e498eb93f961` | cve/CVE-2026-143299/6.1 | 2026-12-11T10:48:54Z virtio_ring-use-shadow-flags-when-detaching-split-de.patch (stable-queue 5adf12246e1c) |

The backport stays in the set. Read the reason in the stable-queue commit and check that the backport does not bring the same problem.

Fix any of these with `fasttrack cve <ID>` (add `--claude` for a Claude-made backport).

## 7.3 (base 7.3.11, `5e357b17c0c2`)

Already in tree: 155

### Not affected (reviewed) (5)

| | CVE | Upstream | Source | Subject |
|---|---|---|---|---|
|  | CVE-2025-68226 | `abd29b6e17a9` | mainline | smb: client: fix incomplete backport in cfids_invalidation_worker() — stable-only fix; no cfids_invalidation_worker(), laundromat worker drops the ref |
|  | CVE-2026-52945 | `168ee1549fa2` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `cfdb22762f90` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `42bc3f45425b` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
|  | CVE-2026-52945 | `e94b369ff82f` | mainline | Revert "wireguard: device: enable threaded NAPI" — reverts a stable-only backport; mainline keeps threaded NAPI |
