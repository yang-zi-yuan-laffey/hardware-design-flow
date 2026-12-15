# 安装 hardware-design-flow 到 DSH 用户级技能目录（Windows PowerShell）
# 用法：在仓库根目录执行 .\install.ps1
$ErrorActionPreference = "Stop"

$src = Split-Path -Parent $MyInvocation.MyCommand.Path
$dst = Join-Path $HOME ".dsh\skills\hardware-design-flow"

New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item (Join-Path $src "SKILL.md") $dst -Force

foreach ($d in @("references", "templates", "scripts")) {
    $from = Join-Path $src $d
    $to = Join-Path $dst $d
    if (Test-Path $to) { Remove-Item $to -Recurse -Force }
    Copy-Item $from $to -Recurse -Force
}

Write-Host "已安装到 $dst"
Write-Host "重启会话后即可用 hardware-design-flow 触发。"
