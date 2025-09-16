# 图片格式转换工具

这个脚本可以将imgs文件夹下的各种格式图片转换为PNG格式。

## 功能特点

- 支持多种图片格式：JPEG, JPG, AVIF, WEBP, BMP, TIFF, GIF等
- 自动处理透明通道（RGBA/LA模式）
- 保持图片质量的同时进行格式转换
- 支持批量转换
- 提供详细的转换进度和结果反馈

## 安装依赖

```bash
pip3 install -r requirements.txt
```

## 使用方法

### 基本用法
```bash
# 转换imgs文件夹中的所有图片为PNG格式（直接替换原文件）
python3 convert_images.py
```

### 高级用法
```bash
# 指定输入文件夹
python3 convert_images.py --input /path/to/images

# 指定输出文件夹
python3 convert_images.py --output /path/to/output

# 保留原始文件（不删除）
python3 convert_images.py --keep

# 查看帮助信息
python3 convert_images.py --help
```

## 输出结果

- 默认情况下，转换后的PNG文件会直接替换原始文件
- 原始文件默认会被删除
- 如果需要保留原始文件，使用`--keep`参数
- 脚本会显示转换进度和成功率

## 示例

转换成功后，你会看到类似以下的输出：

```
🖼️  图片格式转换工具
==================================================
📁 找到 1 个图片文件
📤 输出文件夹: imgs
--------------------------------------------------
✅ 成功转换: imgs/example.avif -> imgs/example.png
🗑️  已删除原文件: imgs/example.avif
--------------------------------------------------
✨ 转换完成! 成功: 1/1
📊 转换成功率: 100.0%
```