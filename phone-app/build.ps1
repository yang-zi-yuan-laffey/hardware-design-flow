# 构建「风扇音频命令」APK —— 不依赖 Gradle，直接用 Android build-tools
# 用法：powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $root "src"
$manifest = Join-Path $root "AndroidManifest.xml"
$outDir = Join-Path $root "out"
$build = Join-Path $root "build"

# --- 找 SDK / JDK ---
$sdk = $env:ANDROID_HOME
if (-not $sdk) { $sdk = Join-Path $env:LOCALAPPDATA "Android\Sdk" }
if (-not (Test-Path $sdk)) { throw "找不到 Android SDK：$sdk" }
$bt = Get-ChildItem (Join-Path $sdk "build-tools") -Directory | Sort-Object Name -Descending | Select-Object -First 1
$plat = Get-ChildItem (Join-Path $sdk "platforms") -Directory | Sort-Object Name -Descending | Select-Object -First 1
$androidJar = Join-Path $plat.FullName "android.jar"
$jdk = "C:\Program Files\Android\Android Studio\jbr"
if (-not (Test-Path (Join-Path $jdk "bin\javac.exe"))) { throw "找不到 JBR：$jdk" }
$env:JAVA_HOME = $jdk
$env:PATH = (Join-Path $jdk "bin") + ";" + $env:PATH
$javac = Join-Path $jdk "bin\javac.exe"
$jar = Join-Path $jdk "bin\jar.exe"
$keytool = Join-Path $jdk "bin\keytool.exe"

if (-not (Test-Path $androidJar)) { throw "找不到 android.jar：$androidJar" }

New-Item -ItemType Directory -Force -Path $outDir, $build | Out-Null
$classes = Join-Path $build "classes"
$dex = Join-Path $build "dex"
Remove-Item $classes, $dex -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $classes, $dex | Out-Null

# --- 1) javac ---
$javaFiles = Get-ChildItem $src -Recurse -Filter *.java | ForEach-Object { $_.FullName }
& $javac -encoding UTF-8 -source 8 -target 8 -Xlint:-options -bootclasspath $androidJar -d $classes $javaFiles
if ($LASTEXITCODE -ne 0) { throw "javac 失败" }

# --- 2) d8 ---
$classesJar = Join-Path $build "classes.jar"
& $jar cf $classesJar -C $classes .
& (Join-Path $bt.FullName "d8.bat") --lib $androidJar --min-api 26 --output $dex $classesJar
if ($LASTEXITCODE -ne 0) { throw "d8 失败" }
$dexFile = Join-Path $dex "classes.dex"
if (-not (Test-Path $dexFile)) { throw "没有生成 classes.dex" }

# --- 3) aapt2 link ---
$baseApk = Join-Path $build "base.apk"
& (Join-Path $bt.FullName "aapt2.exe") link -o $baseApk -I $androidJar --manifest $manifest --min-sdk-version 26 --target-sdk-version 34
if ($LASTEXITCODE -ne 0) { throw "aapt2 link 失败" }

# --- 4) 把 classes.dex 塞进 APK ---
& $jar uf $baseApk -C $dex classes.dex
if ($LASTEXITCODE -ne 0) { throw "jar 追加 dex 失败" }

# --- 5) zipalign ---
$aligned = Join-Path $build "aligned.apk"
& (Join-Path $bt.FullName "zipalign.exe") -f 4 $baseApk $aligned
if ($LASTEXITCODE -ne 0) { throw "zipalign 失败" }

# --- 6) 签名（用 debug keystore） ---
$ks = Join-Path $build "debug.keystore"
if (-not (Test-Path $ks)) {
    & $keytool -genkeypair -v -keystore $ks -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 -storepass android -keypass android -dname "CN=Debug,OU=Dev,O=Dev,L=City,ST=State,C=CN"
    if ($LASTEXITCODE -ne 0) { throw "keytool 失败" }
}
$outApk = Join-Path $outDir "fan-tone.apk"
Remove-Item $outApk -Force -ErrorAction SilentlyContinue
& (Join-Path $bt.FullName "apksigner.bat") sign --ks $ks --ks-pass pass:android --key-pass pass:android --out $outApk $aligned
if ($LASTEXITCODE -ne 0) { throw "apksigner 失败" }

& (Join-Path $bt.FullName "apksigner.bat") verify --verbose $outApk
if ($LASTEXITCODE -ne 0) { throw "签名校验失败" }

Write-Host ""
Write-Host "APK: $outApk"
Write-Host ("大小: {0:N0} bytes" -f (Get-Item $outApk).Length)

