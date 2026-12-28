# Motor 元件与原厂资料

适用于 M2.8P2。位号和接线查[原理图](../../CoralC5-Motor.kicad_sch)和[接口说明](../interfaces.md)。器件外形查[模型来源](../../Models/README.md)。这些文件按原权利人的许可使用。

## 按位号查资料

| 电路 | 资料与用途 |
| --- | --- |
| J1、F1 | [AMASS XT60PW 手册](AMASS_XT60PW.pdf)与[卧式模型](../../Models/AMASS_XT60PW-M_EasyEDA_C98732.step)。按[现行极性](../interfaces.md#电源输入勘误)断电核对 2 脚至 F1。F1 的采购型号和额定电压差异见[替代限制](../bom/README.md) |
| Q1、Q2、SW1 | [DMP3007LK3](DMP3007LK3_DS40137.pdf)与 [SS12D10G5](SS12D10G5_SHOUHAN.pdf)。三脚拨动开关控制栅极 |
| U1、U6、U7 | [AP64500](m28/AP64500_DS41979.pdf)分别产生两路 5 V。[AP2112](https://www.diodes.com/datasheet/download/AP2112.pdf)产生外设 3.3 V |
| U2、U4 | [DRV8874](DRV8874_SLVSF66A.pdf) 第 3 页引脚，第 10～14 页外围元件、驱动模式与 IPROPI，第 39～41 页封装 |
| U3、U5 | [SN74LVC2G17](SN74LVC2G17.pdf)，编码器信号整形 |
| U8、U16 | [TPS25810](m27/TPS25810.pdf)用于 J25、J28 的 Type-C 供电。对应[接口图纸](m27/GCT_USB4125.pdf) |
| U10 | [SGM2531C](SGM2531C_RevA2.pdf) 第 3～5 页引脚与参数，第 11～14 页保护和限流，第 15 页焊盘 |
| U11、U12 | U11 使用 [SN74LV1T125](SN74LV1T125_SCLS745D.pdf)，U12 使用 SN74LVC1G125。核对 [J18 串口方向](../../10_Lichee_Interface.kicad_sch) |
| J8、J19 | [JST XH](https://www.jst-mfg.com/product/index.php?lang=2&series=277) 调试座与 [MX1.25 图纸](m27/MX1256.pdf)。插头方向按板端和线束实物确认 |
| 主控 | [ST DS15137](../../../Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 表 13、14 和[功能分配](../functional-pinout.csv) |

## 屏幕与排针

[中景园 ZJY180S0800TG01 原规格书](https://github.com/SmallCoral/c5-car/blob/1b936e16e70845d13a9f0e41dbcd20ecfca4ad00/Documentation/%E4%B8%AD%E6%99%AF%E5%9B%ADZJY180S0800TG01%E6%8A%80%E6%9C%AF%E8%B5%84%E6%96%99/01-%E8%A7%84%E6%A0%BC%E4%B9%A6%E4%B8%8E%E6%8E%A7%E5%88%B6%E8%8A%AF%E7%89%87%E6%89%8B%E5%86%8C/ZJY180S0800TG01.pdf)第 5～8 页给出电源、背光、针序和安装孔。参见[屏幕尺寸](TFT_dimension_detail.png)及[孔位细节](TFT_hole_offset_detail.png)。排针、聚合物电容及采购资料见[元件记录](m28-resume/README.md)。

## 文件用途

[原始链接](urls.json)与[文件摘要](sha256.json)用于核对资料来源。目录中保留的其他型号包含备选器件和早期参考件，不能直接代替当前 BOM。封装、符号和模型的原有声明见[第三方来源](../../../../THIRD_PARTY.md)。随参考资料保存的 [schematic-design 快照](schematic-design_SKILL.md)来自[上游项目](https://github.com/SmallCoral/schematic-design-skill)，仅用于追溯原始来源。
