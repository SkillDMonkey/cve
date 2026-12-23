#!/bin/bash
# The source files one Armbian kernel config compiles, for fasttrack's low priority (fasttrack/built.py).
# Called by scripts/built-files.py; one target per line of <targets>: "<series> <config> <arch> <board> <branch>".
#   1) Armbian's framework prepares the real tree (kernel, Armbian patches and drivers, config hooks):
#      ./compile.sh rewrite-kernel-config BOARD=<board> BRANCH=<branch> KERNEL_CVE_PATCHES=yes
#      (the tree with the weekly patches, as Armbian's builds will have it)
#   2) in Armbian's build container, `make -n vmlinux modules` on that tree and config lists the sources;
#   3) the tree is deleted.
# W is a work directory with the armbian/build checkout in W/build; the lists go to W/lists/<series>--<config>--<arch>.txt.
# Next to each list: <key>.config, the full kernel config the list was made with (after olddefconfig), and
# <key>.build, the facts of that build (kernel version, ARCH, CROSS_COMPILE, Armbian's patching summary).
# A list that is already there is not made again. Last line: ESITO_FINE.
set -u
W=${1:?work directory}; TUPLE=${2:?targets file}
W=$(cd "$W" && pwd); B=$W/build; P=$W/lists; mkdir -p $P
while read line cfg arch board branch; do
  k=$line--$cfg--$arch; [ -s $P/$k.txt ] && { echo "GIA $k"; continue; }
  t0=$(date +%s)
  ( cd $B && ./compile.sh rewrite-kernel-config BOARD=$board BRANCH=$branch KERNEL_CVE_PATCHES=yes SHARE_LOG=no > $P/$k.framework.log 2>&1 ); rc=$?
  lg=$(ls -t $B/output/logs/log-rewrite-kernel-config-*.log | head -1)
  T=$(sed "s/\x1b\[[0-9;]*m//g" $lg | grep -o "CCACHE_BASEDIR='[^']*'" | tail -1 | sed "s/CCACHE_BASEDIR='\/armbian/${B//\//\\/}/;s/'$//")
  A=$(sed "s/\x1b\[[0-9;]*m//g" $lg | grep -o "'ARCH=[^']*'" | tail -1 | tr -d "'" | cut -d= -f2)
  C=$(sed "s/\x1b\[[0-9;]*m//g" $lg | grep -o "'CROSS_COMPILE=[^']*'" | tail -1 | tr -d "'" | cut -d= -f2)
  sed "s/\x1b\[[0-9;]*m//g" $lg | grep -E "Summary: kernel patching" | tail -1 > $P/$k.patching.txt
  cp $lg $P/$k.framework-dentro.log
  if [ $rc -ne 0 ] || [ -z "$T" ] || [ ! -f "$T/.config" ]; then echo "FRAMEWORK_FALLITO $k rc=$rc T=$T"; continue; fi
  v=$(awk '/^VERSION/{a=$3}/^PATCHLEVEL/{b=$3}/^SUBLEVEL/{c=$3}END{print a"."b"."c}' $T/Makefile)
  case "$v" in $line.*) ;; *) echo "VERSIONE_DIVERSA $k $v"; continue;; esac
  docker run --rm -v $W:$W ghcr.io/armbian/docker-armbian-build:armbian-debian-trixie-latest bash -c "
    set -u; o=$W/o-$k; rm -rf \$o; mkdir -p \$o; cp $T/.config $P/$k.config; cp $T/.config \$o/.config
    # a cross compiler the build image lacks (loongarch64): Debian has it as gcc-<prefix>
    command -v ${C}gcc >/dev/null || { apt-get update -qq && apt-get install -y -qq gcc-${C%-}; } >/dev/null 2>&1
    cd $T && make -s mrproper >/dev/null 2>&1
    make -s -C $T O=\$o ARCH=$A CROSS_COMPILE=$C olddefconfig >\$o/log 2>&1 || { echo OLDDEF_FALLITO; exit 3; }
    grep -E '^(CONFIG|# CONFIG)' $P/$k.config > \$o/a; grep -E '^(CONFIG|# CONFIG)' \$o/.config > \$o/b; diff \$o/a \$o/b > $P/$k.olddef-diff.txt && rm $P/$k.olddef-diff.txt || echo CONFIG_CAMBIATA_DA_OLDDEFCONFIG
    cp \$o/.config $P/$k.config
    make -s -C $T O=\$o ARCH=$A CROSS_COMPILE=$C -j4 prepare scripts >>\$o/log 2>&1 || { echo PREPARE_FALLITO; tail -3 \$o/log; exit 4; }
    make -C $T O=\$o ARCH=$A CROSS_COMPILE=$C -n -k vmlinux modules >\$o/dry 2>\$o/dryerr
    # A driver Makefile that includes a .mk of its own (rtl88x2cs) cannot be followed with O=: all its
    # sources count as built. More files only means fewer fixes marked low priority.
    grep -o -E \"No rule to make target '\$o/[^']+\\.mk'\" \$o/dryerr | sed \"s|.*'\$o/||;s|/[^/]*'\$||\" | sort -u > \$o/mkdirs
    grep 'No rule to make target' \$o/dryerr | grep -v -E \"'vmlinux\\.a'|/lib\\.a'|'vmlinux\\.o'|'built-in\\.a', needed by 'built-in-fixup\\.a'|\\.mk'\" | head -3
    { grep -o -E '$T/[^ ;]+\\.(c|S|rs)\\b' \$o/dry | sed 's|$T/||'
      grep -h -r --include='.*.cmd' -E '^source_[^ ]+ := ' \$o | sed 's/.* := //;s|^$T/||;s|^\\./||'
      echo init/version-timestamp.c
      while read d; do (cd $T && find \"\$d\" -name '*.c'); done < \$o/mkdirs
    } | grep -v '^/' | sort -u | (cd $T && xargs -r ls -d 2>/dev/null) | sort -u > $P/$k.tmp
    rm -rf \$o; chown $(id -u):$(id -g) $P/$k.*" > $P/$k.container.txt 2>&1
  n=$(wc -l < $P/$k.tmp 2>/dev/null || echo 0)
  if grep -q -E "FALLITO|No rule" $P/$k.container.txt || [ "$n" -lt 500 ]; then echo "LISTA_SOSPETTA $k n=$n $(head -2 $P/$k.container.txt | tr '\n' ' ')"; rm -f $P/$k.tmp
  else mv $P/$k.tmp $P/$k.txt
    printf '%s\n' "kernel=$v" "arch=$A" "cross_compile=$C" "patching=$(sed "s/.*Summary: kernel patching: //" $P/$k.patching.txt)" > $P/$k.build
    echo "OK $k $v n=$n $(cat $P/$k.patching.txt | sed 's/.*Summary: //') $(cat $P/$k.container.txt | tr '\n' ' ') $(( $(date +%s)-t0 ))s"; fi
  docker run --rm -v $W:$W ghcr.io/armbian/docker-armbian-build:armbian-debian-trixie-latest rm -rf "$T"
done < "$TUPLE"
echo ESITO_FINE
