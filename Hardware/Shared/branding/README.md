# SmallCoral Logo

这里沿用 [SmallCoral/Coral-Wave](https://github.com/SmallCoral/Coral-Wave/blob/main/Images/coral-logo.svg) 里的珊瑚图案。原始 SVG 和随附的 MIT 许可一并保留，源文件的 Git blob 为 `f04b1f7ec4d30968befcd20e3db8e2c8f75e5ca9`。

彩色渐变不适合普通 PCB 丝印，板上使用透明区域的单色轮廓。转换时把原始 SVG 渲染到 1600×1600 像素，提取轮廓后以不超过 0.012mm 的偏差简化，得到珊瑚主体和六个气泡，共七个实心多边形。轮廓保存在 coral-logo-silkscreen.svg，宽高约为 11mm。

Core 的本地封装 `DevBoard:Logo_SmallCoral_11mm` 包含这组图形和下方的 `Designed by SmallCoral` 署名，可作为一组移动。它只有正面丝印，没有焊盘，也不进入 BOM 或贴片坐标文件。当前中心在 X 67.5、Y 58.5mm，名字采用 KiCad 默认字体，字高 0.9mm、笔画 0.15mm。

Expansion 的 [LOGO1](../../CoralC5-Expansion/DevBoard.pretty/Logo_SmallCoral_9p2mm.kicad_mod) 沿用上述七个轮廓，等比缩至 9.2 mm，下方署名 `SmallCoral`。图案中心在 (194.40, 112.65) mm，位于 J3 网口右侧。整个封装只含正面丝印和隐藏字段，排除在 BOM 和贴片坐标之外。

Core 的 SW1、SW2、SW5 分别对应正面丝印 RESET、BOOT0、USER。位置和使用方法见 [Core 板卡说明](../../CoralC5-Core/README.md)。
