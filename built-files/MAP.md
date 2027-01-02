# Map of the Armbian kernel configs

Written by `scripts/built-files.py` on every run; do not edit. Sources: `config/kernel/*.config` of
armbian/build, <https://github.armbian.com/image-info.json>, `series:` in `fasttrack.yaml`, `index.json`.

## The count

| Step | Configs | Meaning |
|---|---|---|
| files in `config/kernel/` | 139 | every kernel config in armbian/build |
| used by at least one board | 110 | `LINUXCONFIG` of a board/branch entry in `image-info.json` (438 boards) |
| on a series this repository follows | 75 | 6.1, 6.12, 6.18, 7.3 |
| with a list of built files | 75 | `built-files/<series>--<config>--<arch>.txt.xz` |

A config counts when a board builds it and its kernel is of a followed series, from the stable tree or from a
vendor tree. The fixes reach stable-tree kernels only; the lists say what Armbian builds of a series. A series
with a missing list is not complete, and nothing in it gets low priority.

## Per series

| Series | Stable configs | Vendor configs | With a list | Boards |
|---|---|---|---|---|
| 6.1 | 0 | 5 | 5 of 5 | 102 |
| 6.12 | 7 | 3 | 10 of 10 | 81 |
| 6.18 | 11 | 9 | 20 of 20 | 50 |
| 7.3 | 37 | 3 | 40 of 40 | 327 |

## The configs that count

`Full config` is the kernel config the list was made with, after `olddefconfig` (`xz -dc` to read it).

| Series | Config | Arch | Tree | Boards | List | Full config |
|---|---|---|---|---|---|---|
| 6.1 | `linux-imx8ulp-vendor` | arm64 | Avnet/linux-imx 78ce688d5a792c053827e1ed | 1 | yes | [config](6.1--linux-imx8ulp-vendor--arm64.config.xz) |
| 6.1 | `linux-rk35xx-vendor` | arm64 | armbian/linux-rockchip rk-6.1-rkr7.2 | 92 | yes | [config](6.1--linux-rk35xx-vendor--arm64.config.xz) |
| 6.1 | `linux-rockchip-rv1106-vendor` | armhf | armbian/linux-rockchip rk-6.1-rkr7.2 | 2 | yes | [config](6.1--linux-rockchip-rv1106-vendor--armhf.config.xz) |
| 6.1 | `linux-rockchip-rv1126-vendor` | armhf | armbian/linux-rockchip rk-6.1-rkr7.2 | 1 | yes | [config](6.1--linux-rockchip-rv1126-vendor--armhf.config.xz) |
| 6.1 | `linux-rockchip-vendor` | armhf | armbian/linux-rockchip rk-6.1-rkr7.2 | 6 | yes | [config](6.1--linux-rockchip-vendor--armhf.config.xz) |
| 6.12 | `linux-ls1046a-ask-current` | arm64 | stable | 1 | yes | [config](6.12--linux-ls1046a-ask-current--arm64.config.xz) |
| 6.12 | `linux-meson-current` | armhf | stable | 3 | yes | [config](6.12--linux-meson-current--armhf.config.xz) |
| 6.12 | `linux-sunxi-legacy` | armhf | stable | 39 | yes | [config](6.12--linux-sunxi-legacy--armhf.config.xz) |
| 6.12 | `linux-sunxi64-legacy` | arm64 | stable | 26 | yes | [config](6.12--linux-sunxi64-legacy--arm64.config.xz) |
| 6.12 | `linux-uefi-arm64-legacy` | arm64 | stable | 1 | yes | [config](6.12--linux-uefi-arm64-legacy--arm64.config.xz) |
| 6.12 | `linux-uefi-riscv64-legacy` | riscv64 | stable | 1 | yes | [config](6.12--linux-uefi-riscv64-legacy--riscv64.config.xz) |
| 6.12 | `linux-uefi-x86-legacy` | amd64 | stable | 2 | yes | [config](6.12--linux-uefi-x86-legacy--amd64.config.xz) |
| 6.12 | `linux-k3-beagle-vendor` | arm64 | beagleboard/linux v6.12.49-ti-arm64-r56 | 2 | yes | [config](6.12--linux-k3-beagle-vendor--arm64.config.xz) |
| 6.12 | `linux-k3-beagle-vendor-rt` | arm64 | beagleboard/linux v6.12.49-ti-arm64-r56 | 2 | yes | [config](6.12--linux-k3-beagle-vendor-rt--arm64.config.xz) |
| 6.12 | `linux-rk35xx-vendor-next` | arm64 | armbian/linux-rockchip rk-6.12-rkr1.1 | 6 | yes | [config](6.12--linux-rk35xx-vendor-next--arm64.config.xz) |
| 6.18 | `linux-cix-p1-current` | arm64 | stable | 1 | yes | [config](6.18--linux-cix-p1-current--arm64.config.xz) |
| 6.18 | `linux-filogic-oldlts` | arm64 | stable | 2 | yes | [config](6.18--linux-filogic-oldlts--arm64.config.xz) |
| 6.18 | `linux-imx6-oldlts` | armhf | stable | 2 | yes | [config](6.18--linux-imx6-oldlts--armhf.config.xz) |
| 6.18 | `linux-imx8m-current` | arm64 | stable | 5 | yes | [config](6.18--linux-imx8m-current--arm64.config.xz) |
| 6.18 | `linux-imx93-current` | arm64 | stable | 3 | yes | [config](6.18--linux-imx93-current--arm64.config.xz) |
| 6.18 | `linux-mt7623-current` | armhf | stable | 1 | yes | [config](6.18--linux-mt7623-current--armhf.config.xz) |
| 6.18 | `linux-mvebu-legacy` | armhf | stable | 1 | yes | [config](6.18--linux-mvebu-legacy--armhf.config.xz) |
| 6.18 | `linux-mvebu64-current` | arm64 | stable | 1 | yes | [config](6.18--linux-mvebu64-current--arm64.config.xz) |
| 6.18 | `linux-odroidu2-current` | armhf | stable | 3 | yes | [config](6.18--linux-odroidu2-current--armhf.config.xz) |
| 6.18 | `linux-sm8250-current` | arm64 | stable | 3 | yes | [config](6.18--linux-sm8250-current--arm64.config.xz) |
| 6.18 | `linux-sm8550-current` | arm64 | stable | 4 | yes | [config](6.18--linux-sm8550-current--arm64.config.xz) |
| 6.18 | `linux-agilex5-current` | arm64 | altera-fpga/linux-socfpga QPDS26.1_REL_GSRD_PR | 1 | yes | [config](6.18--linux-agilex5-current--arm64.config.xz) |
| 6.18 | `linux-bcm2711-oldlts` | arm64 | raspberrypi/linux rpi-6.18.y | 1 | yes | [config](6.18--linux-bcm2711-oldlts--arm64.config.xz) |
| 6.18 | `linux-k3-tq-vendor` | arm64 | tq-systems/linux-tqmaxx d1f6c258293a1c6cf568c78e | 2 | yes | [config](6.18--linux-k3-tq-vendor--arm64.config.xz) |
| 6.18 | `linux-k3-vendor` | arm64 | TexasInstruments/ti-linux-kernel 12.00.00.07 | 13 | yes | [config](6.18--linux-k3-vendor--arm64.config.xz) |
| 6.18 | `linux-k3-vendor-edge` | arm64 | TexasInstruments/ti-linux-kernel ti-linux-6.18.y | 10 | yes | [config](6.18--linux-k3-vendor-edge--arm64.config.xz) |
| 6.18 | `linux-k3-vendor-rt` | arm64 | TexasInstruments/ti-linux-kernel 12.00.00.07 | 13 | yes | [config](6.18--linux-k3-vendor-rt--arm64.config.xz) |
| 6.18 | `linux-spacemit-current` | riscv64 | jmontleon/kernel-ark fedora-6.18.y-riscv-k1.0 | 5 | yes | [config](6.18--linux-spacemit-current--riscv64.config.xz) |
| 6.18 | `linux-spacemit-k3-current` | riscv64 | jmontleon/kernel-ark fedora-6.18.y-riscv-k3.0 | 1 | yes | [config](6.18--linux-spacemit-k3-current--riscv64.config.xz) |
| 6.18 | `linux-spacemit-k3-legacy` | riscv64 | spacemit-com/linux-6.18 k3-br-v1.0.y | 2 | yes | [config](6.18--linux-spacemit-k3-legacy--riscv64.config.xz) |
| 7.3 | `linux-cix-p1-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-cix-p1-edge--arm64.config.xz) |
| 7.3 | `linux-d1-current` | riscv64 | stable | 1 | yes | [config](7.3--linux-d1-current--riscv64.config.xz) |
| 7.3 | `linux-filogic-current` | arm64 | stable | 4 | yes | [config](7.3--linux-filogic-current--arm64.config.xz) |
| 7.3 | `linux-genio-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-genio-edge--arm64.config.xz) |
| 7.3 | `linux-imx6-current` | armhf | stable | 2 | yes | [config](7.3--linux-imx6-current--armhf.config.xz) |
| 7.3 | `linux-imx8m-edge` | arm64 | stable | 4 | yes | [config](7.3--linux-imx8m-edge--arm64.config.xz) |
| 7.3 | `linux-imx93-edge` | arm64 | stable | 3 | yes | [config](7.3--linux-imx93-edge--arm64.config.xz) |
| 7.3 | `linux-k3-beagle-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-k3-beagle-edge--arm64.config.xz) |
| 7.3 | `linux-k3-edge` | arm64 | stable | 11 | yes | [config](7.3--linux-k3-edge--arm64.config.xz) |
| 7.3 | `linux-k3-tq-edge` | arm64 | stable | 2 | yes | [config](7.3--linux-k3-tq-edge--arm64.config.xz) |
| 7.3 | `linux-meson-s4t7-current` | arm64 | stable | 2 | yes | [config](7.3--linux-meson-s4t7-current--arm64.config.xz) |
| 7.3 | `linux-meson64-current` | arm64 | stable | 29 | yes | [config](7.3--linux-meson64-current--arm64.config.xz) |
| 7.3 | `linux-mvebu-current` | armhf | stable | 4 | yes | [config](7.3--linux-mvebu-current--armhf.config.xz) |
| 7.3 | `linux-mvebu64-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-mvebu64-edge--arm64.config.xz) |
| 7.3 | `linux-odroidu2-edge` | armhf | stable | 3 | yes | [config](7.3--linux-odroidu2-edge--armhf.config.xz) |
| 7.3 | `linux-odroidxu4-edge` | armhf | stable | 1 | yes | [config](7.3--linux-odroidxu4-edge--armhf.config.xz) |
| 7.3 | `linux-qcs6490-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-qcs6490-edge--arm64.config.xz) |
| 7.3 | `linux-qrb2210-current` | arm64 | stable | 1 | yes | [config](7.3--linux-qrb2210-current--arm64.config.xz) |
| 7.3 | `linux-realtek-rtd129x-current` | arm64 | stable | 2 | yes | [config](7.3--linux-realtek-rtd129x-current--arm64.config.xz) |
| 7.3 | `linux-rockchip-current` | armhf | stable | 3 | yes | [config](7.3--linux-rockchip-current--armhf.config.xz) |
| 7.3 | `linux-rockchip64-current` | arm64 | stable | 127 | yes | [config](7.3--linux-rockchip64-current--arm64.config.xz) |
| 7.3 | `linux-s5p6818-current` | arm64 | stable | 3 | yes | [config](7.3--linux-s5p6818-current--arm64.config.xz) |
| 7.3 | `linux-sc8280xp-current` | arm64 | stable | 3 | yes | [config](7.3--linux-sc8280xp-current--arm64.config.xz) |
| 7.3 | `linux-sm8450-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-sm8450-edge--arm64.config.xz) |
| 7.3 | `linux-sm8750-edge` | arm64 | stable | 2 | yes | [config](7.3--linux-sm8750-edge--arm64.config.xz) |
| 7.3 | `linux-sophgo-sg200x-arm64-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-sophgo-sg200x-arm64-edge--arm64.config.xz) |
| 7.3 | `linux-sophgo-sg200x-riscv64-edge` | riscv64 | stable | 1 | yes | [config](7.3--linux-sophgo-sg200x-riscv64-edge--riscv64.config.xz) |
| 7.3 | `linux-sun60iw2-edge` | arm64 | stable | 1 | yes | [config](7.3--linux-sun60iw2-edge--arm64.config.xz) |
| 7.3 | `linux-sunxi-current` | armhf | stable | 43 | yes | [config](7.3--linux-sunxi-current--armhf.config.xz) |
| 7.3 | `linux-sunxi64-current` | arm64 | stable | 55 | yes | [config](7.3--linux-sunxi64-current--arm64.config.xz) |
| 7.3 | `linux-uefi-arm64-cloud` | arm64 | stable | 1 | yes | [config](7.3--linux-uefi-arm64-cloud--arm64.config.xz) |
| 7.3 | `linux-uefi-arm64-current` | arm64 | stable | 3 | yes | [config](7.3--linux-uefi-arm64-current--arm64.config.xz) |
| 7.3 | `linux-uefi-arm64-dt-current` | arm64 | stable | 3 | yes | [config](7.3--linux-uefi-arm64-dt-current--arm64.config.xz) |
| 7.3 | `linux-uefi-loong64-current` | loong64 | stable | 1 | yes | [config](7.3--linux-uefi-loong64-current--loong64.config.xz) |
| 7.3 | `linux-uefi-riscv64-current` | riscv64 | stable | 1 | yes | [config](7.3--linux-uefi-riscv64-current--riscv64.config.xz) |
| 7.3 | `linux-uefi-x86-cloud` | amd64 | stable | 1 | yes | [config](7.3--linux-uefi-x86-cloud--amd64.config.xz) |
| 7.3 | `linux-uefi-x86-current` | amd64 | stable | 3 | yes | [config](7.3--linux-uefi-x86-current--amd64.config.xz) |
| 7.3 | `linux-bcm2711-current` | arm64 | raspberrypi/linux rpi-7.3.y | 1 | yes | [config](7.3--linux-bcm2711-current--arm64.config.xz) |
| 7.3 | `linux-sc8280xp-vendor` | arm64 | radxa/kernel linux-7.3.6 | 2 | yes | [config](7.3--linux-sc8280xp-vendor--arm64.config.xz) |
| 7.3 | `linux-sprd-ums512-edge` | arm64 | crackerjacques/linux-mainline-sprd 736addef621117635b6bd1e1 | 1 | yes | [config](7.3--linux-sprd-ums512-edge--arm64.config.xz) |

## Configs on series this repository does not follow

No patch set exists for these series, so no list is made.

| Series | Config | Arch | Tree | Boards |
|---|---|---|---|---|
| 5.10 | `linux-nuvoton-ma35d1-vendor` | arm64 | OpenNuvoton/MA35D1_linux-5.10.y master | 1 |
| 5.15 | `linux-meson-s7-vendor` | arm64 | jethome-iot/linux-kernel linux-s7-5.15 | 1 |
| 5.15 | `linux-sun55iw3-syterkit-legacy` | arm64 | AvaotaSBC/linux linux-5.15 | 1 |
| 6.6 | `linux-odroidxu4-current` | armhf | hardkernel/linux odroid-6.6.y | 1 |
| 6.6 | `linux-phytium-embedded-vendor` | arm64 | armbian/phytium-linux-kernel linux-6.6 | 1 |
| 6.6 | `linux-spacemit-legacy` | riscv64 | jmontleon/linux-bianbu linux-6.6.y | 5 |
| 6.6 | `linux-starfive2-vendor` | riscv64 | starfive-tech/linux JH7110_VisionFive2_6.6.y | 1 |
| 6.6 | `linux-sun60iw2-vendor` | arm64 | orangepi-xunlong/linux-orangepi orange-pi-6.6-sun60iw2 | 7 |
| 6.6 | `linux-xpressreal-t3-6.6` | arm64 | XpressReal/linux v6.6.54-xpressreal-t3 | 1 |
| 6.19 | `linux-sm8250-edge` | arm64 | stable | 3 |
| 7.0 | `linux-qcs6490-vendor` | arm64 | radxa/kernel linux-7.0.11 | 1 |
| 7.1 | `linux-sm8550-sheng-edge` | arm64 | ianchb/sm8550-mainline sheng-7.1.8 | 1 |
| 7.2 | `linux-mt7623-edge` | armhf | stable | 1 |
| 7.2 | `linux-sm8550-edge` | arm64 | stable | 3 |
| 7.4 | `linux-bcm2711-edge` | arm64 | raspberrypi/linux rpi-7.4.y | 1 |
| 7.4 | `linux-filogic-edge` | arm64 | stable | 4 |
| 7.4 | `linux-imx6-edge` | armhf | stable | 2 |
| 7.4 | `linux-meson-s4t7-edge` | arm64 | stable | 2 |
| 7.4 | `linux-meson64-edge` | arm64 | stable | 30 |
| 7.4 | `linux-mvebu-edge` | armhf | stable | 4 |
| 7.4 | `linux-qrb2210-edge` | arm64 | stable | 1 |
| 7.4 | `linux-realtek-rtd129x-edge` | arm64 | stable | 2 |
| 7.4 | `linux-rockchip-edge` | armhf | stable | 3 |
| 7.4 | `linux-rockchip64-bleedingedge` | arm64 | stable | 1 |
| 7.4 | `linux-rockchip64-edge` | arm64 | stable | 155 |
| 7.4 | `linux-s5p6818-edge` | arm64 | stable | 3 |
| 7.4 | `linux-sc8280xp-edge` | arm64 | stable | 3 |
| 7.4 | `linux-spacemit-edge` | riscv64 | jmontleon/kernel-ark fedora-7.4.y-riscv-omni. | 2 |
| 7.4 | `linux-spacemit-k3-edge` | riscv64 | jmontleon/kernel-ark fedora-7.4.y-riscv-omni. | 1 |
| 7.4 | `linux-sunxi-edge` | armhf | stable | 42 |
| 7.4 | `linux-sunxi64-edge` | arm64 | stable | 56 |
| 7.4 | `linux-uefi-arm64-edge` | arm64 | stable | 3 |
| 7.4 | `linux-uefi-loong64-edge` | loong64 | stable | 1 |
| 7.4 | `linux-uefi-riscv64-edge` | riscv64 | stable | 1 |
| 7.4 | `linux-uefi-x86-edge` | amd64 | stable | 3 |

## Config files no board uses

Not in `image-info.json`: no Armbian image builds them.

`linux-arm64-wdk2023`, `linux-d1-edge`, `linux-genio-vendor`, `linux-imx7d-current`, `linux-imx7d-legacy`, `linux-ls1046a-current`, `linux-meson64-bleedingedge`, `linux-meson64-oldlts`, `linux-mvebu64-legacy`, `linux-odroidu2-bleedingedge`, `linux-rockchip-oldlts`, `linux-rockchip64-oldlts`, `linux-sm8550-sheng-bleedingedge`, `linux-sophgo-sg200x-arm64-bleedingedge`, `linux-sophgo-sg200x-riscv64-bleedingedge`, `linux-starfive-edge`, `linux-sunxi-oldlts`, `linux-sunxi64-oldlts`, `linux-thead-current`, `linux-thead-edge`, `linux-thead-legacy`, `linux-uefi-arm64-bleedingedge`, `linux-uefi-arm64-oldlts`, `linux-uefi-loong64-oldlts`, `linux-uefi-riscv64-oldlts`, `linux-uefi-x86-bleedingedge`, `linux-uefi-x86-oldlts`, `linux-virtual-current`, `linux-zynq-legacy`
