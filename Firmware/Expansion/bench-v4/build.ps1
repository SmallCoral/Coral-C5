# Build-only helper. It never connects to the probe or writes hardware.
param([string]$RepoRoot = (Resolve-Path "$PSScriptRoot/../../..").Path)
$ErrorActionPreference="Stop"
$fw=Join-Path $RepoRoot "Firmware/STM32C5A3VGT6_cmake"
$gi=(Get-ChildItem -Path $fw -Recurse -File -Filter core_cm33.h | Select-Object -First 1).DirectoryName
$bt=$PSScriptRoot
Get-Command arm-none-eabi-gcc,arm-none-eabi-size,arm-none-eabi-objcopy,arm-none-eabi-nm -ErrorAction Stop | Select-Object -ExpandProperty Name
& arm-none-eabi-gcc --version | Select-Object -First 1
Push-Location -LiteralPath $bt; try {
 & arm-none-eabi-gcc -std=gnu11 -Os -g3 "-ffile-prefix-map=$RepoRoot=." "-ffile-prefix-map=$bt=." -Wall -Wextra -Werror -mcpu=cortex-m33 -mthumb -mfloat-abi=soft -ffreestanding -fno-builtin -fno-common -ffunction-sections -fdata-sections -fno-unwind-tables -DSTM32C5A3xx -I "$fw/stm32c5xx_dfp/Include" -I "$gi" -nostdlib -nostartfiles -T bench.ld '-Wl,--gc-sections,-Map=bench.map' bench.c -lgcc -o bench.elf
 if ($LASTEXITCODE){throw "ARM build failed"}
 & arm-none-eabi-size bench.elf
 & arm-none-eabi-objcopy -O binary -j .text -j .data bench.elf bench.bin
 if ($LASTEXITCODE) {throw "ARM build failed"}
 $d=[IO.File]::ReadAllBytes("$bt/bench.bin"); if($d.Length -lt 600 -or $d.Length -gt 0x2000 -or [BitConverter]::ToUInt32($d,0) -ne 0x20040000 -or ([BitConverter]::ToUInt32($d,4) -band 0xffffe001) -ne 0x08000001){ throw "size or vectors wrong"}
 $img=[byte[]]::new(8192); $d.CopyTo($img,0); for($i=$d.Length;$i -lt 8192;$i++){$img[$i]=255}
 [IO.File]::WriteAllBytes("$bt/bench.bin",$img)
 Write-Output ("Flash bytes {0} padded {1} stack+entry {2}" -f $d.Length,$img.Length,[BitConverter]::ToString($img,0,8))
 & arm-none-eabi-nm -n bench.elf | Select-String 'reset|fault|main|leds|eth_start|ticks|rxbuf|_eb'
} finally {Pop-Location}
