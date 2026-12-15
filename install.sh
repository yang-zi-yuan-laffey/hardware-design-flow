#!/usr/bin/env bash
# 安装 hardware-design-flow 到 DSH 用户级技能目录（Linux / macOS）
# 用法：在仓库根目录执行 ./install.sh
set -euo pipefail

src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
dst="${DSH_HOME:-$HOME/.dsh}/skills/hardware-design-flow"

mkdir -p "$dst"
cp "$src/SKILL.md" "$dst/SKILL.md"
for d in references templates scripts; do
  rm -rf "$dst/$d"
  cp -R "$src/$d" "$dst/$d"
done

echo "已安装到 $dst"
echo "重启会话后即可用 hardware-design-flow 触发。"
