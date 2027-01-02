# Armbian kernel config profile

Written by `scripts/config-profile.py` from the full configs in this directory, checked with [kernel-hardening-checker](https://github.com/a13xp0p0v/kernel-hardening-checker) `b2acfd4f8fba` (armbian/build `f992d96df82a`). Do not edit.

Every failed kernel config check falls in one category:

| Category | Rule | Failures |
|---|---|---|
| Armbian, architecture | fails on every config of the architecture | 3176 |
| Armbian, family | fails on every config of the family (families with two or more configs) | 2184 |
| Line | only this config fails it | 9 |
| Misaligned | several configs fail it, not their whole architecture or family | 2063 |
| **All** | 71 configs | **7432** |

Of these, 1759 are options that are not in the config at all. For 222 of them another config of the same kernel (version, architecture and source tree) has the option, so that kernel has it and an option it depends on is off; for the other 1537, it is not known whether that kernel has the option.

**Provisional:** 3 known configs have no full config here (`6.18--linux-spacemit-k3-current--riscv64`, `6.18--linux-spacemit-k3-legacy--riscv64`, `7.3--linux-sc8280xp-vendor--arm64`). The conclusions for these architectures and families are provisional: an Armbian failure there may be one of a single config. Architectures: arm64, riscv64; families: sc8280xp/arm64, spacemit-k3/riscv64.

**Not checked:** the checker does not support the architecture of `7.3--linux-uefi-loong64-current--loong64`.

Of the line and misaligned failures, 654 are set in armbian/build's `config/kernel/<config>.config` (a maintainer's choice) and 1418 are not (the kernel's default, or set by another option).

## Configs furthest from the profile

38 of 71 configs fail 10 or more misaligned checks. For these the decision can be one for the whole config (bring it to the profile) rather than one per option. `Not set` counts the failures whose option is not in the config file: the kernel's default, seldom a choice.

| Config | Misaligned | Set in its config file | Not set |
|---|---|---|---|
| `7.3--linux-sophgo-sg200x-arm64-edge--arm64` | 76 | 17 | 59 |
| `7.3--linux-meson64-current--arm64` | 73 | 25 | 48 |
| `7.3--linux-sm8750-edge--arm64` | 71 | 17 | 54 |
| `6.18--linux-sm8250-current--arm64` | 71 | 16 | 55 |
| `7.3--linux-rockchip64-current--arm64` | 70 | 24 | 46 |
| `7.3--linux-meson-s4t7-current--arm64` | 69 | 18 | 51 |
| `6.18--linux-sm8550-current--arm64` | 69 | 16 | 53 |
| `7.3--linux-genio-edge--arm64` | 68 | 24 | 44 |
| `7.3--linux-sun60iw2-edge--arm64` | 67 | 13 | 54 |
| `7.3--linux-s5p6818-current--arm64` | 67 | 13 | 54 |
| `6.18--linux-agilex5-current--arm64` | 67 | 13 | 54 |
| `6.1--linux-imx8ulp-vendor--arm64` | 67 | 17 | 50 |
| `7.3--linux-uefi-arm64-dt-current--arm64` | 66 | 32 | 34 |
| `7.3--linux-sc8280xp-current--arm64` | 66 | 35 | 31 |
| `7.3--linux-realtek-rtd129x-current--arm64` | 66 | 13 | 53 |
| `7.3--linux-qcs6490-edge--arm64` | 66 | 33 | 33 |
| `6.12--linux-meson-current--armhf` | 66 | 19 | 47 |
| `7.3--linux-sm8450-edge--arm64` | 62 | 14 | 48 |
| `7.3--linux-qrb2210-current--arm64` | 62 | 11 | 51 |
| `6.18--linux-mt7623-current--armhf` | 62 | 18 | 44 |
| `7.3--linux-sprd-ums512-edge--arm64` | 59 | 10 | 49 |
| `6.12--linux-ls1046a-ask-current--arm64` | 57 | 9 | 48 |
| `7.3--linux-odroidxu4-edge--armhf` | 55 | 15 | 40 |
| `6.12--linux-uefi-x86-legacy--amd64` | 52 | 35 | 17 |
| `6.1--linux-rockchip-rv1126-vendor--armhf` | 48 | 14 | 34 |
| `7.3--linux-uefi-x86-current--amd64` | 41 | 33 | 8 |
| `6.1--linux-rockchip-rv1106-vendor--armhf` | 40 | 8 | 32 |
| `6.12--linux-uefi-arm64-legacy--arm64` | 39 | 30 | 9 |
| `7.3--linux-d1-current--riscv64` | 37 | 16 | 21 |
| `7.3--linux-uefi-arm64-current--arm64` | 36 | 27 | 9 |
| `7.3--linux-uefi-x86-cloud--amd64` | 30 | 1 | 29 |
| `6.18--linux-spacemit-current--riscv64` | 29 | 6 | 23 |
| `7.3--linux-sophgo-sg200x-riscv64-edge--riscv64` | 27 | 5 | 22 |
| `7.3--linux-uefi-arm64-cloud--arm64` | 23 | 1 | 22 |
| `7.3--linux-rockchip-current--armhf` | 23 | 11 | 12 |
| `6.1--linux-rockchip-vendor--armhf` | 16 | 7 | 9 |
| `7.3--linux-sunxi64-current--arm64` | 15 | 3 | 12 |
| `6.18--linux-k3-vendor-rt--arm64` | 14 | 6 | 8 |

Every line and misaligned failure carries a tag: **written** when its option is set in the config file, **not written** when it is not, **unknown** when armbian/build has no config file for that config.

## Misaligned options

One decision each: align the configs that fail it, or keep it as an Armbian choice.

| Option | Configs | Written | Not written | Unknown | Families | Checker list | Reason |
|---|---|---|---|---|---|---|---|
| `CONFIG_LSM_MMAP_MIN_ADDR` | 30 | 10 | 20 | 0 | 28 | defconfig | self_protection |
| `CONFIG_MAGIC_SYSRQ` | 29 | 28 | 1 | 0 | 27 | clipos | cut_attack_surface |
| `CONFIG_MAGIC_SYSRQ_SERIAL` | 29 | 0 | 29 | 0 | 27 | grapheneos | cut_attack_surface |
| `CONFIG_ARM64_PAN` | 28 | 1 | 27 | 0 | 26 | defconfig | self_protection |
| `CONFIG_DEBUG_FS` | 28 | 16 | 12 | 0 | 26 | grsec | cut_attack_surface |
| `CONFIG_HARDENED_USERCOPY_DEFAULT_ON` | 28 | 0 | 28 | 0 | 26 | kspp | self_protection |
| `CONFIG_INET_DIAG` | 28 | 14 | 14 | 0 | 26 | kspp | cut_attack_surface |
| `CONFIG_KSM` | 28 | 28 | 0 | 0 | 26 | clipos | cut_attack_surface |
| `CONFIG_STAGING` | 28 | 28 | 0 | 0 | 26 | clipos | cut_attack_surface |
| `CONFIG_BUG_ON_DATA_CORRUPTION` | 27 | 0 | 27 | 0 | 27 | kspp | self_protection |
| `CONFIG_CRYPTO_USER_API` | 27 | 0 | 27 | 0 | 25 | maintainer | cut_attack_surface |
| `CONFIG_CRYPTO_USER_API_RNG` | 27 | 27 | 0 | 0 | 25 | maintainer | cut_attack_surface |
| `CONFIG_RSEQ` | 26 | 0 | 26 | 0 | 26 | grsec | cut_attack_surface |
| `CONFIG_SHUFFLE_PAGE_ALLOCATOR` | 26 | 0 | 26 | 0 | 26 | kspp | self_protection |
| `CONFIG_SLAB_BUCKETS` | 26 | 0 | 26 | 0 | 26 | kspp | self_protection |
| `CONFIG_SLAB_FREELIST_HARDENED` | 26 | 0 | 26 | 0 | 26 | kspp | self_protection |
| `CONFIG_SLAB_FREELIST_RANDOM` | 26 | 0 | 26 | 0 | 26 | kspp | self_protection |
| `CONFIG_UPROBE_EVENTS` | 26 | 0 | 26 | 0 | 23 | grsec | cut_attack_surface |
| `CONFIG_VT` | 26 | 0 | 26 | 0 | 26 | maintainer | cut_attack_surface |
| `CONFIG_CACHESTAT_SYSCALL` | 25 | 0 | 25 | 0 | 25 | grsec | cut_attack_surface |
| `CONFIG_COMPAT` | 25 | 21 | 4 | 0 | 23 | kspp | cut_attack_surface |
| `CONFIG_DEVMEM` | 25 | 0 | 25 | 0 | 25 | kspp | cut_attack_surface |
| `CONFIG_IO_STRICT_DEVMEM` | 25 | 0 | 25 | 0 | 25 | kspp | cut_attack_surface |
| `CONFIG_KCMP` | 25 | 0 | 25 | 0 | 25 | grsec | cut_attack_surface |
| `CONFIG_LIST_HARDENED` | 25 | 0 | 25 | 0 | 25 | kspp | self_protection |
| `CONFIG_SECURITY_DMESG_RESTRICT` | 25 | 0 | 25 | 0 | 25 | kspp | cut_attack_surface |
| `CONFIG_SECURITY_YAMA` | 25 | 0 | 25 | 0 | 25 | kspp | security_policy |
| `CONFIG_BLK_DEV_WRITE_MOUNTED` | 24 | 0 | 24 | 0 | 24 | a13xp0p0v | cut_attack_surface |
| `CONFIG_HARDENED_USERCOPY` | 24 | 0 | 24 | 0 | 24 | kspp | self_protection |
| `CONFIG_HARDENED_USERCOPY_FALLBACK` | 24 | 0 | 24 | 0 | 24 | kspp | self_protection |
| `CONFIG_HARDENED_USERCOPY_PAGESPAN` | 24 | 0 | 24 | 0 | 24 | kspp | self_protection |
| `CONFIG_KEXEC` | 24 | 24 | 0 | 0 | 22 | kspp | cut_attack_surface |
| `CONFIG_LEGACY_TIOCSTI` | 24 | 0 | 24 | 0 | 23 | kspp | cut_attack_surface |
| `CONFIG_ARCH_MMAP_RND_COMPAT_BITS` | 23 | 0 | 23 | 0 | 22 | a13xp0p0v | harden_userspace |
| `CONFIG_CRYPTO_USER_API_HASH` | 23 | 23 | 0 | 0 | 21 | maintainer | cut_attack_surface |
| `CONFIG_DEVPORT` | 23 | 0 | 23 | 0 | 23 | grsec | cut_attack_surface |
| `CONFIG_EFI_DISABLE_PCI_DMA` | 23 | 0 | 23 | 0 | 23 | kspp | self_protection |
| `CONFIG_FB` | 23 | 23 | 0 | 0 | 23 | maintainer | cut_attack_surface |
| `CONFIG_CRYPTO_USER_API_ENABLE_OBSOLETE` | 22 | 0 | 22 | 0 | 22 | maintainer | cut_attack_surface |
| `CONFIG_DEBUG_WX` | 22 | 0 | 22 | 0 | 22 | defconfig | self_protection |
| `CONFIG_FORTIFY_SOURCE` | 22 | 0 | 22 | 0 | 22 | kspp | self_protection |
| `CONFIG_FTRACE` | 22 | 0 | 22 | 0 | 22 | a13xp0p0v | cut_attack_surface |
| `CONFIG_INIT_ON_ALLOC_DEFAULT_ON` | 22 | 0 | 22 | 0 | 22 | kspp | self_protection |
| `CONFIG_RESET_ATTACK_MITIGATION` | 22 | 0 | 22 | 0 | 22 | kspp | self_protection |
| `CONFIG_RODATA_FULL_DEFAULT_ENABLED` | 22 | 0 | 22 | 0 | 21 | defconfig | self_protection |
| `CONFIG_SCHED_CORE` | 22 | 0 | 22 | 0 | 22 | kspp | self_protection |
| `CONFIG_UBSAN_BOUNDS` | 22 | 0 | 22 | 0 | 21 | kspp | self_protection |
| `CONFIG_UBSAN_LOCAL_BOUNDS` | 22 | 0 | 22 | 0 | 21 | kspp | self_protection |
| `CONFIG_UBSAN_SANITIZE_ALL` | 22 | 0 | 22 | 0 | 21 | kspp | self_protection |
| `CONFIG_CRASH_DUMP` | 21 | 1 | 20 | 0 | 21 | clipos | cut_attack_surface |
| `CONFIG_CRYPTO_USER_API_SKCIPHER` | 21 | 21 | 0 | 0 | 19 | maintainer | cut_attack_surface |
| `CONFIG_FUNCTION_TRACER` | 21 | 17 | 4 | 0 | 21 | grsec | cut_attack_surface |
| `CONFIG_GENERIC_TRACER` | 21 | 0 | 21 | 0 | 21 | grsec | cut_attack_surface |
| `CONFIG_KEXEC_FILE` | 21 | 20 | 1 | 0 | 19 | clipos | cut_attack_surface |
| `CONFIG_KPROBES` | 21 | 21 | 0 | 0 | 21 | lockdown | cut_attack_surface |
| `CONFIG_KPROBE_EVENTS` | 21 | 0 | 21 | 0 | 21 | grsec | cut_attack_surface |
| `CONFIG_PROC_PAGE_MONITOR` | 21 | 0 | 21 | 0 | 21 | grsec | cut_attack_surface |
| `CONFIG_PROC_VMCORE` | 21 | 0 | 21 | 0 | 21 | grsec | cut_attack_surface |
| `CONFIG_LEGACY_PTYS` | 20 | 0 | 20 | 0 | 20 | kspp | cut_attack_surface |
| `CONFIG_WERROR` | 20 | 0 | 20 | 0 | 20 | defconfig | self_protection |
| `CONFIG_KFENCE` | 19 | 0 | 19 | 0 | 18 | kspp | self_protection |
| `CONFIG_RANDOMIZE_KSTACK_OFFSET_DEFAULT` | 19 | 0 | 19 | 0 | 19 | kspp | self_protection |
| `CONFIG_HIBERNATION` | 18 | 18 | 0 | 0 | 16 | kspp | cut_attack_surface |
| `CONFIG_ARM64_SW_TTBR0_PAN` | 17 | 0 | 17 | 0 | 17 | kspp | self_protection |
| `CONFIG_CRYPTO_USER_API_AEAD` | 17 | 17 | 0 | 0 | 15 | maintainer | cut_attack_surface |
| `CONFIG_KFENCE_SAMPLE_INTERVAL` | 17 | 0 | 17 | 0 | 17 | kspp | self_protection |
| `CONFIG_TLS` | 17 | 11 | 6 | 0 | 15 | grsec | cut_attack_surface |
| `CONFIG_BINFMT_MISC` | 16 | 16 | 0 | 0 | 16 | kspp | cut_attack_surface |
| `CONFIG_HW_RANDOM_TPM` | 16 | 0 | 16 | 0 | 16 | kspp | self_protection |
| `CONFIG_IP_SCTP` | 16 | 11 | 5 | 0 | 15 | grsec | cut_attack_surface |
| `CONFIG_ACPI_TABLE_UPGRADE` | 15 | 0 | 15 | 0 | 15 | clipos | cut_attack_surface |
| `CONFIG_EFI_CUSTOM_SSDT_OVERLAYS` | 15 | 0 | 15 | 0 | 15 | clipos | cut_attack_surface |
| `CONFIG_SECURITY_LANDLOCK` | 15 | 0 | 15 | 0 | 15 | kspp | security_policy |
| `CONFIG_TIPC` | 15 | 15 | 0 | 0 | 13 | grsec | cut_attack_surface |
| `CONFIG_CHECKPOINT_RESTORE` | 14 | 14 | 0 | 0 | 12 | grsec | cut_attack_surface |
| `CONFIG_CORESIGHT` | 14 | 14 | 0 | 0 | 12 | a13xp0p0v | cut_attack_surface |
| `CONFIG_MPTCP` | 13 | 13 | 0 | 0 | 11 | grsec | cut_attack_surface |
| `CONFIG_SECURITY_SELINUX_DEVELOP` | 13 | 0 | 13 | 0 | 11 | kspp | security_policy |
| `CONFIG_XFS_ONLINE_SCRUB_STATS` | 13 | 0 | 13 | 0 | 13 | grsec | cut_attack_surface |
| `CONFIG_BLK_DEV_UBLK` | 12 | 12 | 0 | 0 | 10 | grsec | cut_attack_surface |
| `CONFIG_STRICT_DEVMEM` | 11 | 5 | 6 | 0 | 11 | kspp | cut_attack_surface |
| `CONFIG_SUNRPC_DEBUG` | 11 | 11 | 0 | 0 | 9 | grsec | cut_attack_surface |
| `CONFIG_ARM_SMMU_DISABLE_BYPASS_BY_DEFAULT` | 10 | 3 | 7 | 0 | 9 | defconfig | self_protection |
| `CONFIG_COMPAT_BRK` | 10 | 0 | 10 | 0 | 10 | kspp | cut_attack_surface |
| `CONFIG_STACK_TRACER` | 9 | 9 | 0 | 0 | 7 | grsec | cut_attack_surface |
| `CONFIG_USERFAULTFD` | 9 | 9 | 0 | 0 | 7 | grsec | cut_attack_surface |
| `CONFIG_ARM_SMMU` | 8 | 1 | 7 | 0 | 8 | defconfig | self_protection |
| `CONFIG_HIST_TRIGGERS` | 8 | 8 | 0 | 0 | 6 | grsec | cut_attack_surface |
| `CONFIG_N_GSM` | 8 | 8 | 0 | 0 | 6 | maintainer | cut_attack_surface |
| `CONFIG_VIDEO_VIVID` | 8 | 8 | 0 | 0 | 6 | a13xp0p0v | cut_attack_surface |
| `CONFIG_XFS_SUPPORT_V4` | 8 | 2 | 6 | 0 | 8 | a13xp0p0v | cut_attack_surface |
| `CONFIG_ACPI_CONFIGFS` | 7 | 7 | 0 | 0 | 5 | grsec | cut_attack_surface |
| `CONFIG_BLK_DEV_IO_TRACE` | 7 | 7 | 0 | 0 | 5 | grsec | cut_attack_surface |
| `CONFIG_SECURITY_SELINUX_BOOTPARAM` | 7 | 7 | 0 | 0 | 7 | kspp | security_policy |
| `CONFIG_SLUB_DEBUG` | 7 | 7 | 0 | 0 | 7 | defconfig | self_protection |
| `CONFIG_STACKPROTECTOR_STRONG` | 7 | 4 | 3 | 0 | 7 | defconfig | self_protection |
| `CONFIG_ARM64_GCS` | 6 | 0 | 6 | 0 | 5 | defconfig | harden_userspace |
| `CONFIG_IOMMU_DEFAULT_DMA_STRICT` | 6 | 0 | 6 | 0 | 6 | kspp | self_protection |
| `CONFIG_MODULE_FORCE_LOAD` | 6 | 6 | 0 | 0 | 6 | kspp | cut_attack_surface |
| `CONFIG_PROC_KCORE` | 6 | 6 | 0 | 0 | 6 | kspp | cut_attack_surface |
| `CONFIG_ZSMALLOC_STAT` | 6 | 6 | 0 | 0 | 6 | grsec | cut_attack_surface |
| `CONFIG_DEBUG_CREDENTIALS` | 5 | 0 | 5 | 0 | 5 | kspp | self_protection |
| `CONFIG_DEFAULT_MMAP_MIN_ADDR` | 5 | 0 | 5 | 0 | 5 | kspp | self_protection |
| `CONFIG_EFI_TEST` | 5 | 5 | 0 | 0 | 3 | lockdown | cut_attack_surface |
| `CONFIG_INIT_STACK_ALL_ZERO` | 5 | 0 | 5 | 0 | 5 | defconfig | self_protection |
| `CONFIG_RANDOMIZE_BASE` | 5 | 0 | 5 | 0 | 5 | kspp | self_protection |
| `CONFIG_HWPOISON_INJECT` | 4 | 4 | 0 | 0 | 4 | grsec | cut_attack_surface |
| `CONFIG_IOMMU_SUPPORT` | 4 | 4 | 0 | 0 | 4 | defconfig | self_protection |
| `CONFIG_IO_URING` | 4 | 0 | 4 | 0 | 4 | grsec | cut_attack_surface |
| `CONFIG_IP_DCCP` | 4 | 4 | 0 | 0 | 4 | a13xp0p0v | cut_attack_surface |
| `CONFIG_MTD_PHRAM` | 4 | 4 | 0 | 0 | 2 | grsec | cut_attack_surface |
| `CONFIG_MTD_SLRAM` | 4 | 4 | 0 | 0 | 2 | grsec | cut_attack_surface |
| `CONFIG_RANDOMIZE_MODULE_REGION_FULL` | 4 | 1 | 3 | 0 | 4 | defconfig | self_protection |
| `CONFIG_USELIB` | 4 | 4 | 0 | 0 | 4 | grsec | cut_attack_surface |
| `CONFIG_ARM_PAN` | 3 | 0 | 3 | 0 | 3 | defconfig | self_protection |
| `CONFIG_BPF_JIT_ALWAYS_ON` | 3 | 0 | 3 | 0 | 3 | clipos | cut_attack_surface |
| `CONFIG_BUG` | 3 | 3 | 0 | 0 | 3 | defconfig | self_protection |
| `CONFIG_CPU_SW_DOMAIN_PAN` | 3 | 3 | 0 | 0 | 3 | defconfig | self_protection |
| `CONFIG_DEBUG_ALIGN_RODATA` | 3 | 0 | 3 | 0 | 3 | defconfig | self_protection |
| `CONFIG_HARDEN_EL2_VECTORS` | 3 | 0 | 3 | 0 | 3 | defconfig | self_protection |
| `CONFIG_STACKPROTECTOR` | 3 | 3 | 0 | 0 | 3 | defconfig | self_protection |
| `CONFIG_STACKPROTECTOR_PER_TASK` | 3 | 0 | 3 | 0 | 3 | defconfig | self_protection |
| `CONFIG_STRICT_KERNEL_RWX` | 3 | 3 | 0 | 0 | 3 | defconfig | self_protection |
| `CONFIG_STRICT_MODULE_RWX` | 3 | 0 | 3 | 0 | 3 | defconfig | self_protection |
| `CONFIG_ARCH_MMAP_RND_BITS` | 2 | 0 | 2 | 0 | 1 | a13xp0p0v | harden_userspace |
| `CONFIG_ARM64_BTI` | 2 | 2 | 0 | 0 | 2 | defconfig | harden_userspace |
| `CONFIG_ARM64_PTR_AUTH` | 2 | 2 | 0 | 0 | 2 | defconfig | harden_userspace |
| `CONFIG_ARM64_PTR_AUTH_KERNEL` | 2 | 0 | 2 | 0 | 2 | defconfig | self_protection |
| `CONFIG_ARM_SMMU_V3` | 2 | 0 | 2 | 0 | 2 | defconfig | self_protection |
| `CONFIG_BLK_DEV_FD` | 2 | 2 | 0 | 0 | 1 | maintainer | cut_attack_surface |
| `CONFIG_ERRATA_THEAD_GHOSTWRITE` | 2 | 0 | 2 | 0 | 2 | defconfig | self_protection |
| `CONFIG_HARDEN_BRANCH_HISTORY` | 2 | 2 | 0 | 0 | 2 | defconfig | self_protection |
| `CONFIG_HARDEN_BRANCH_PREDICTOR` | 2 | 2 | 0 | 0 | 2 | defconfig | self_protection |
| `CONFIG_IA32_EMULATION` | 2 | 2 | 0 | 0 | 1 | kspp | cut_attack_surface |
| `CONFIG_INTEL_IOMMU_DEFAULT_ON` | 2 | 2 | 0 | 0 | 1 | kspp | self_protection |
| `CONFIG_LATENCYTOP` | 2 | 2 | 0 | 0 | 2 | grsec | cut_attack_surface |
| `CONFIG_MEM_SOFT_DIRTY` | 2 | 2 | 0 | 0 | 1 | grsec | cut_attack_surface |
| `CONFIG_MITIGATION_SLS` | 2 | 0 | 2 | 0 | 1 | kspp | self_protection |
| `CONFIG_MMIOTRACE` | 2 | 2 | 0 | 0 | 1 | a13xp0p0v | cut_attack_surface |
| `CONFIG_NOTIFIER_ERROR_INJECTION` | 2 | 2 | 0 | 0 | 2 | grsec | cut_attack_surface |
| `CONFIG_PUNIT_ATOM_DEBUG` | 2 | 2 | 0 | 0 | 1 | grsec | cut_attack_surface |
| `CONFIG_SLAB_MERGE_DEFAULT` | 2 | 0 | 2 | 0 | 2 | kspp | self_protection |
| `CONFIG_UNMAP_KERNEL_AT_EL0` | 2 | 2 | 0 | 0 | 2 | defconfig | self_protection |
| `CONFIG_VMSPLIT_3G` | 2 | 0 | 2 | 0 | 2 | defconfig | harden_userspace |
| `CONFIG_X86_INTEL_TSX_MODE_OFF` | 2 | 0 | 2 | 0 | 1 | defconfig | cut_attack_surface |
| `CONFIG_X86_KERNEL_IBT` | 2 | 2 | 0 | 0 | 1 | defconfig | self_protection |
| `CONFIG_X86_USER_SHADOW_STACK` | 2 | 0 | 2 | 0 | 1 | kspp | harden_userspace |
| `CONFIG_ZERO_CALL_USED_REGS` | 2 | 0 | 2 | 0 | 1 | kspp | self_protection |
| `CONFIG_ARM64_E0PD` | 1 | 1 | 0 | 0 | 1 | defconfig | self_protection |
| `CONFIG_ARM64_EPAN` | 1 | 0 | 1 | 0 | 1 | defconfig | self_protection |
| `CONFIG_ARM64_MTE` | 1 | 0 | 1 | 0 | 1 | defconfig | self_protection |

## Per config

| Config | Family | Arch profile | Family profile | Line | Misaligned |
|---|---|---|---|---|---|
| `6.1--linux-imx8ulp-vendor--arm64` | imx8ulp/arm64 | 41 | 0 | `CONFIG_CPU_MITIGATIONS` (not written), `CONFIG_DRM_LEGACY` (not written), `CONFIG_NOUVEAU_LEGACY_CTX_SUPPORT` (not written) | 67 (17 written, 50 not written) |
| `6.1--linux-rk35xx-vendor--arm64` | rk35xx/arm64 | 41 | 67 | 0 | 1 (0 written, 1 not written) |
| `6.1--linux-rockchip-rv1106-vendor--armhf` | rockchip-rv1106/armhf | 41 | 0 | 0 | 40 (8 written, 32 not written) |
| `6.1--linux-rockchip-rv1126-vendor--armhf` | rockchip-rv1126/armhf | 41 | 0 | 0 | 48 (14 written, 34 not written) |
| `6.1--linux-rockchip-vendor--armhf` | rockchip/armhf | 41 | 32 | 0 | 16 (7 written, 9 not written) |
| `6.12--linux-k3-beagle-vendor--arm64` | k3-beagle/arm64 | 41 | 61 | 0 | 1 (0 written, 1 not written) |
| `6.12--linux-k3-beagle-vendor-rt--arm64` | k3-beagle/arm64 | 41 | 61 | 0 | 1 (0 written, 1 not written) |
| `6.12--linux-ls1046a-ask-current--arm64` | ls1046a-ask/arm64 | 41 | 0 | `CONFIG_IOMMU_DEFAULT_PASSTHROUGH` (written) | 57 (9 written, 48 not written) |
| `6.12--linux-meson-current--armhf` | meson/armhf | 41 | 0 | 0 | 66 (19 written, 47 not written) |
| `6.12--linux-rk35xx-vendor-next--arm64` | rk35xx/arm64 | 41 | 67 | 0 | 3 (0 written, 3 not written) |
| `6.12--linux-sunxi-legacy--armhf` | sunxi/armhf | 41 | 42 | 0 | 5 (2 written, 3 not written) |
| `6.12--linux-sunxi64-legacy--arm64` | sunxi64/arm64 | 41 | 59 | 0 | 6 (4 written, 2 not written) |
| `6.12--linux-uefi-arm64-legacy--arm64` | uefi-arm64/arm64 | 41 | 37 | 0 | 39 (30 written, 9 not written) |
| `6.12--linux-uefi-riscv64-legacy--riscv64` | uefi-riscv64/riscv64 | 73 | 23 | 0 | 3 (0 written, 3 not written) |
| `6.12--linux-uefi-x86-legacy--amd64` | uefi-x86/amd64 | 76 | 0 | `CONFIG_X86_X32_ABI` (written) | 52 (35 written, 17 not written) |
| `6.18--linux-agilex5-current--arm64` | agilex5/arm64 | 41 | 0 | 0 | 67 (13 written, 54 not written) |
| `6.18--linux-bcm2711-oldlts--arm64` | bcm2711/arm64 | 41 | 72 | 0 | 0 |
| `6.18--linux-cix-p1-current--arm64` | cix-p1/arm64 | 41 | 61 | 0 | 0 |
| `6.18--linux-filogic-oldlts--arm64` | filogic/arm64 | 41 | 55 | 0 | 5 (4 written, 1 not written) |
| `6.18--linux-imx6-oldlts--armhf` | imx6/armhf | 41 | 52 | 0 | 0 |
| `6.18--linux-imx8m-current--arm64` | imx8m/arm64 | 41 | 68 | 0 | 0 |
| `6.18--linux-imx93-current--arm64` | imx93/arm64 | 41 | 68 | 0 | 0 |
| `6.18--linux-k3-tq-vendor--arm64` | k3-tq/arm64 | 41 | 63 | 0 | 5 (1 written, 4 not written) |
| `6.18--linux-k3-vendor--arm64` | k3/arm64 | 41 | 59 | 0 | 6 (4 written, 2 not written) |
| `6.18--linux-k3-vendor-edge--arm64` | k3/arm64 | 41 | 59 | 0 | 6 (4 written, 2 not written) |
| `6.18--linux-k3-vendor-rt--arm64` | k3/arm64 | 41 | 59 | 0 | 14 (6 written, 8 not written) |
| `6.18--linux-mt7623-current--armhf` | mt7623/armhf | 41 | 0 | 0 | 62 (18 written, 44 not written) |
| `6.18--linux-mvebu-legacy--armhf` | mvebu/armhf | 41 | 48 | 0 | 0 |
| `6.18--linux-mvebu64-current--arm64` | mvebu64/arm64 | 41 | 76 | 0 | 0 |
| `6.18--linux-odroidu2-current--armhf` | odroidu2/armhf | 41 | 41 | 0 | 0 |
| `6.18--linux-sm8250-current--arm64` | sm8250/arm64 | 41 | 0 | 0 | 71 (16 written, 55 not written) |
| `6.18--linux-sm8550-current--arm64` | sm8550/arm64 | 41 | 0 | 0 | 69 (16 written, 53 not written) |
| `6.18--linux-spacemit-current--riscv64` | spacemit/riscv64 | 73 | 0 | 0 | 29 (6 written, 23 not written) |
| `7.3--linux-bcm2711-current--arm64` | bcm2711/arm64 | 41 | 72 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-cix-p1-edge--arm64` | cix-p1/arm64 | 41 | 61 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-d1-current--riscv64` | d1/riscv64 | 73 | 0 | 0 | 37 (16 written, 21 not written) |
| `7.3--linux-filogic-current--arm64` | filogic/arm64 | 41 | 55 | 0 | 9 (0 written, 9 not written) |
| `7.3--linux-genio-edge--arm64` | genio/arm64 | 41 | 0 | 0 | 68 (24 written, 44 not written) |
| `7.3--linux-imx6-current--armhf` | imx6/armhf | 41 | 52 | 0 | 0 |
| `7.3--linux-imx8m-edge--arm64` | imx8m/arm64 | 41 | 68 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-imx93-edge--arm64` | imx93/arm64 | 41 | 68 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-k3-beagle-edge--arm64` | k3-beagle/arm64 | 41 | 61 | 0 | 4 (1 written, 3 not written) |
| `7.3--linux-k3-edge--arm64` | k3/arm64 | 41 | 59 | 0 | 6 (3 written, 3 not written) |
| `7.3--linux-k3-tq-edge--arm64` | k3-tq/arm64 | 41 | 63 | 0 | 2 (1 written, 1 not written) |
| `7.3--linux-meson-s4t7-current--arm64` | meson-s4t7/arm64 | 41 | 0 | 0 | 69 (18 written, 51 not written) |
| `7.3--linux-meson64-current--arm64` | meson64/arm64 | 41 | 0 | 0 | 73 (25 written, 48 not written) |
| `7.3--linux-mvebu-current--armhf` | mvebu/armhf | 41 | 48 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-mvebu64-edge--arm64` | mvebu64/arm64 | 41 | 76 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-odroidu2-edge--armhf` | odroidu2/armhf | 41 | 41 | 0 | 0 |
| `7.3--linux-odroidxu4-edge--armhf` | odroidxu4/armhf | 41 | 0 | 0 | 55 (15 written, 40 not written) |
| `7.3--linux-qcs6490-edge--arm64` | qcs6490/arm64 | 41 | 0 | 0 | 66 (33 written, 33 not written) |
| `7.3--linux-qrb2210-current--arm64` | qrb2210/arm64 | 41 | 0 | 0 | 62 (11 written, 51 not written) |
| `7.3--linux-realtek-rtd129x-current--arm64` | realtek-rtd129x/arm64 | 41 | 0 | 0 | 66 (13 written, 53 not written) |
| `7.3--linux-rockchip-current--armhf` | rockchip/armhf | 41 | 32 | 0 | 23 (11 written, 12 not written) |
| `7.3--linux-rockchip64-current--arm64` | rockchip64/arm64 | 41 | 0 | 0 | 70 (24 written, 46 not written) |
| `7.3--linux-s5p6818-current--arm64` | s5p6818/arm64 | 41 | 0 | 0 | 67 (13 written, 54 not written) |
| `7.3--linux-sc8280xp-current--arm64` | sc8280xp/arm64 | 41 | 0 | 0 | 66 (35 written, 31 not written) |
| `7.3--linux-sm8450-edge--arm64` | sm8450/arm64 | 41 | 0 | 0 | 62 (14 written, 48 not written) |
| `7.3--linux-sm8750-edge--arm64` | sm8750/arm64 | 41 | 0 | 0 | 71 (17 written, 54 not written) |
| `7.3--linux-sophgo-sg200x-arm64-edge--arm64` | sophgo-sg200x-arm64/arm64 | 41 | 0 | 0 | 76 (17 written, 59 not written) |
| `7.3--linux-sophgo-sg200x-riscv64-edge--riscv64` | sophgo-sg200x-riscv64/riscv64 | 73 | 0 | 0 | 27 (5 written, 22 not written) |
| `7.3--linux-sprd-ums512-edge--arm64` | sprd-ums512/arm64 | 41 | 0 | 0 | 59 (10 written, 49 not written) |
| `7.3--linux-sun60iw2-edge--arm64` | sun60iw2/arm64 | 41 | 0 | 0 | 67 (13 written, 54 not written) |
| `7.3--linux-sunxi-current--armhf` | sunxi/armhf | 41 | 42 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-sunxi64-current--arm64` | sunxi64/arm64 | 41 | 59 | 0 | 15 (3 written, 12 not written) |
| `7.3--linux-uefi-arm64-cloud--arm64` | uefi-arm64/arm64 | 41 | 37 | 0 | 23 (1 written, 22 not written) |
| `7.3--linux-uefi-arm64-current--arm64` | uefi-arm64/arm64 | 41 | 37 | 0 | 36 (27 written, 9 not written) |
| `7.3--linux-uefi-arm64-dt-current--arm64` | uefi-arm64-dt/arm64 | 41 | 0 | `CONFIG_CRASH_DM_CRYPT` (written) | 66 (32 written, 34 not written) |
| `7.3--linux-uefi-riscv64-current--riscv64` | uefi-riscv64/riscv64 | 73 | 23 | 0 | 1 (0 written, 1 not written) |
| `7.3--linux-uefi-x86-cloud--amd64` | uefi-x86/amd64 | 76 | 0 | `CONFIG_INTEL_IOMMU_SVM` (not written) | 30 (1 written, 29 not written) |
| `7.3--linux-uefi-x86-current--amd64` | uefi-x86/amd64 | 76 | 0 | `CONFIG_KGDB` (written), `CONFIG_LIVEPATCH` (written) | 41 (33 written, 8 not written) |
