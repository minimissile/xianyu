#!/usr/bin/env python3
"""
图片格式转换脚本
将imgs文件夹下的所有图片转换为PNG格式
支持常见的图片格式：JPEG, JPG, AVIF, WEBP, BMP, TIFF等
"""

import os
import sys
from pathlib import Path
from PIL import Image
import argparse

def convert_image_to_png(input_path, output_path):
    """
    将单个图片文件转换为PNG格式
    
    Args:
        input_path (str): 输入图片路径
        output_path (str): 输出PNG图片路径
    
    Returns:
        bool: 转换是否成功
    """
    try:
        # 打开图片
        with Image.open(input_path) as img:
            # 如果图片有透明通道，保持RGBA模式
            # 否则转换为RGB模式（PNG支持两种模式）
            if img.mode in ('RGBA', 'LA'):
                # 保持透明通道
                img = img.convert('RGBA')
            else:
                # 转换为RGB模式
                img = img.convert('RGB')
            
            # 保存为PNG格式
            img.save(output_path, 'PNG', optimize=True)
            print(f"✅ 成功转换: {input_path} -> {output_path}")
            return True
            
    except Exception as e:
        print(f"❌ 转换失败: {input_path} - 错误: {str(e)}")
        return False

def get_supported_extensions():
    """
    获取支持的图片格式扩展名
    
    Returns:
        set: 支持的文件扩展名集合
    """
    return {'.jpg', '.jpeg', '.avif', '.webp', '.bmp', '.tiff', '.tif', '.gif'}

def convert_images_in_folder(input_folder, output_folder=None, keep_original=False):
    """
    转换文件夹中的所有图片为PNG格式
    
    Args:
        input_folder (str): 输入文件夹路径
        output_folder (str): 输出文件夹路径，如果为None则直接在输入文件夹中替换
        keep_original (bool): 是否保留原始文件
    
    Returns:
        tuple: (成功转换数量, 总文件数量)
    """
    input_path = Path(input_folder)
    
    if not input_path.exists():
        print(f"❌ 输入文件夹不存在: {input_folder}")
        return 0, 0
    
    # 设置输出文件夹
    if output_folder is None:
        output_path = input_path  # 直接在原文件夹中替换
    else:
        output_path = Path(output_folder)
        # 只有指定了输出文件夹才创建
        output_path.mkdir(exist_ok=True)
    
    # 获取支持的文件扩展名
    supported_extensions = get_supported_extensions()
    
    # 查找所有支持的图片文件
    image_files = []
    for ext in supported_extensions:
        image_files.extend(input_path.glob(f"*{ext}"))
        image_files.extend(input_path.glob(f"*{ext.upper()}"))
    
    if not image_files:
        print(f"📁 在文件夹 {input_folder} 中没有找到支持的图片文件")
        print(f"支持的格式: {', '.join(supported_extensions)}")
        return 0, 0
    
    print(f"📁 找到 {len(image_files)} 个图片文件")
    print(f"📤 输出文件夹: {output_path}")
    print("-" * 50)
    
    success_count = 0
    
    for image_file in image_files:
        # 生成输出文件名（将扩展名改为.png）
        output_filename = image_file.stem + ".png"
        output_file_path = output_path / output_filename
        
        # 转换图片
        if convert_image_to_png(str(image_file), str(output_file_path)):
            success_count += 1
            
            # 如果不保留原始文件，则删除原文件
            if not keep_original:
                try:
                    image_file.unlink()
                    print(f"🗑️  已删除原文件: {image_file}")
                except Exception as e:
                    print(f"⚠️  删除原文件失败: {image_file} - {str(e)}")
    
    print("-" * 50)
    print(f"✨ 转换完成! 成功: {success_count}/{len(image_files)}")
    
    return success_count, len(image_files)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="将图片转换为PNG格式")
    parser.add_argument("--input", "-i", default="imgs", 
                       help="输入文件夹路径 (默认: imgs)")
    parser.add_argument("--output", "-o", default=None,
                       help="输出文件夹路径 (默认: 直接在输入文件夹中替换)")
    parser.add_argument("--keep", "-k", action="store_true",
                       help="保留原始文件 (默认: 删除原始文件并替换为PNG)")
    
    args = parser.parse_args()
    
    print("🖼️  图片格式转换工具")
    print("=" * 50)
    
    # 执行转换
    success, total = convert_images_in_folder(
        input_folder=args.input,
        output_folder=args.output,
        keep_original=args.keep
    )
    
    if total > 0:
        success_rate = (success / total) * 100
        print(f"📊 转换成功率: {success_rate:.1f}%")
    
    return 0 if success == total else 1

if __name__ == "__main__":
    sys.exit(main())