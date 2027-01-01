---
title: 压缩包各种类型解压脚本（适合套娃题）
author: joke
blog_name: joke的小世界
blog_url: https://simple9656.github.io/
source_url: https://simple9656.github.io/2026/01/05/%E5%8E%8B%E7%BC%A9%E5%8C%85%E5%90%84%E7%A7%8D%E7%B1%BB%E5%9E%8B%E8%A7%A3%E5%8E%8B%E8%84%9A%E6%9C%AC%EF%BC%88%E9%80%82%E5%90%88%E5%A5%97%E5%A8%83%E9%A2%98%EF%BC%89
published_at: '2026-01-05'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- ctf
- misc
summary: 压缩包全解压脚本：1234567891011121314151617181920212223242526272829303132333435363738394041424344454647484950515253545556575859606162636465666768697071727374757677787980...
license: 版权归原作者所有
content_hash: sha256:23e466a62f1ca9000fe2c2703b01d48236fcd1327d88e1c429eb82e700410fc9
---

> **原文标题**：压缩包各种类型解压脚本（适合套娃题）
> **作者 / 博客**：joke（[joke的小世界](https://simple9656.github.io/)）
> **原文链接**：<https://simple9656.github.io/2026/01/05/%E5%8E%8B%E7%BC%A9%E5%8C%85%E5%90%84%E7%A7%8D%E7%B1%BB%E5%9E%8B%E8%A7%A3%E5%8E%8B%E8%84%9A%E6%9C%AC%EF%BC%88%E9%80%82%E5%90%88%E5%A5%97%E5%A8%83%E9%A2%98%EF%BC%89>
> **发布日期**：2026-01-05 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 压缩包全解压脚本：

```
import os
import shutil
import zipfile
import tarfile
import gzip
import bz2
import lzma
import py7zr
import time

# --- 配置 ---
START_ARCHIVE = 'layer_1000.7z'
WORKING_DIR = 'temp_extraction_folder'
FINAL_DIR = 'final_content'

# ----------------

def is_archive(filename):
    """根据文件名后缀判断是否是支持的压缩文件类型（更强大的版本）"""
    fn_lower = filename.lower()

    # 标准的以点开头的扩展名
    supported_extensions = [
        '.7z', '.zip', '.tar', '.gz', '.tgz',
        '.bz2', '.tbz2', '.xz', '.txz'
    ]
    for ext in supported_extensions:
        if fn_lower.endswith(ext):
            return True

    # <-- 修改: 增加对 'tar_gz' 这类非标准后缀的检查
    if fn_lower.endswith(('tar_gz', 'tar_bz2', 'tar_xz')):
        return True

    return False

def decompress_once(file_path, destination_dir):
    """
    对单个文件进行一次解压操作
    返回新解压出的文件名列表
    """
    print(f"-> 正在解压: {os.path.basename(file_path)}")

    before_files = set(os.listdir(destination_dir))

    try:
        filename_lower = file_path.lower()

        # <-- 修改: 将 'tar_gz' 等非标准名称加入 tarfile 的处理逻辑中
        # 优先处理 tar 系列压缩包，因为它们可能包含 .gz, .bz2 等后缀
        if filename_lower.endswith(
                ('.tar', '.tar.gz', '.tgz', '.tar.bz2', '.tbz2', '.tar.xz', '.txz', 'tar_gz', 'tar_bz2', 'tar_xz')):
            # 'r:*' 模式可以自动检测压缩类型 (gz, bz2, xz)
            with tarfile.open(file_path, 'r:*') as t:
                t.extractall(path=destination_dir)
        elif filename_lower.endswith('.7z'):
            with py7zr.SevenZipFile(file_path, mode='r') as z:
                z.extractall(path=destination_dir)
        elif filename_lower.endswith('.zip'):
            with zipfile.ZipFile(file_path, 'r') as z:
                z.extractall(path=destination_dir)
        elif filename_lower.endswith('.gz'):
            output_path = os.path.join(destination_dir, os.path.basename(file_path)[:-3])
            with gzip.open(file_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
        elif filename_lower.endswith('.bz2'):
            output_path = os.path.join(destination_dir, os.path.basename(file_path)[:-4])
            with bz2.open(file_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
        elif filename_lower.endswith('.xz'):
            output_path = os.path.join(destination_dir, os.path.basename(file_path)[:-3])
            with lzma.open(file_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
        else:
            print(f"不支持的文件类型: {file_path}")
            return []

    except Exception as e:
        print(f"解压 {os.path.basename(file_path)} 时发生错误: {e}")
        # 尝试继续，比如 tarfile 可能会因为文件不是 tar 格式而报错
        return None

    after_files = set(os.listdir(destination_dir))
    new_files = after_files - before_files

    return [os.path.join(destination_dir, f) for f in new_files]

def main():
    """主执行函数"""
    start_time = time.time()

    if not os.path.exists(START_ARCHIVE):
        print(f"错误：初始压缩包 '{START_ARCHIVE}' 不存在！")
        return

    if os.path.exists(WORKING_DIR):
        shutil.rmtree(WORKING_DIR)
    os.makedirs(WORKING_DIR)

    if os.path.exists(FINAL_DIR):
        shutil.rmtree(FINAL_DIR)
    os.makedirs(FINAL_DIR)

    current_file = os.path.join(WORKING_DIR, os.path.basename(START_ARCHIVE))
    shutil.copy(START_ARCHIVE, current_file)

    layer_count = 0
    while current_file and is_archive(current_file):
        layer_count += 1
        print(f"\n--- 第 {layer_count} 层 ---")

        new_files = decompress_once(current_file, WORKING_DIR)

        if new_files is None:
            print("解压过程出错，程序终止。")
            break

        old_file_to_remove = current_file

        if not new_files:
            print("解压后未产生新文件，可能已是最后一层。")
            current_file = None  # 终止循环
        elif len(new_files) == 1:
            current_file = new_files[0]
        else:
            print(f"警告：解压后得到 {len(new_files)} 个文件。将自动寻找下一个压缩包。")
            next_archive = None
            for f in new_files:
                if is_archive(f):
                    next_archive = f
                    print(f"找到下一个目标: {os.path.basename(f)}")
                    break
            if not next_archive:
                print("在解压出的多个文件中未找到下一个压缩包，程序终止。")
            current_file = next_archive

        try:
            if os.path.exists(old_file_to_remove):
                os.remove(old_file_to_remove)
                print(f"<- 已清理: {os.path.basename(old_file_to_remove)}")
        except OSError as e:
            print(f"清理文件失败: {e}")

    # 循环结束，处理最终文件
    final_file_path = current_file if current_file else old_file_to_remove
    if os.path.exists(final_file_path):
        print("\n==========================================")
        print("🎉 解压完成！已找到最底层文件。")
        final_filename = os.path.basename(final_file_path)
        destination_path = os.path.join(FINAL_DIR, final_filename)
        shutil.move(final_file_path, destination_path)
        print(f"最终文件 '{final_filename}' 已移动到 '{FINAL_DIR}' 文件夹中。")

        try:
            with open(destination_path, 'r', encoding='utf-8') as f:
                content = f.read(200)
                print("\n文件内容预览:")
                print("--------------------")
                print(content)
                print("--------------------")
                if "flag" in content.lower() or "{" in content:
                    print("提示：在文件中找到了 'flag' 或 '{' 等关键词！")
                    if "flag{I_lOve_Y0u}" in content:
                        print("\n>>> 恭喜！Flag找到了！<<<")
        except Exception:
            print("无法以文本方式读取最终文件，它可能是二进制文件。")
    else:
        print("\n未能找到最终文件。")

    shutil.rmtree(WORKING_DIR)
    print(f"临时工作目录 '{WORKING_DIR}' 已被清理。")

    end_time = time.time()
    print(f"\n总耗时: {end_time - start_time:.2f} 秒")

if __name__ == '__main__':
    main()
```
