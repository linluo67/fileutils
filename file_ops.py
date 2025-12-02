import os
import shutil


def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def write_file(filepath, content):
    with open(filepath, 'w', encoding='utf-8') as f:
        return f.write(content)


def copy_file(src, dst):
    if not os.path.exists(src):
        raise FileNotFoundError(f"Source file not found: {src}")
    shutil.copy2(src, dst)
    return dst


def delete_file(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    os.remove(filepath)


def rename_file(old_path, new_path):
    if not os.path.exists(old_path):
        raise FileNotFoundError(f"File not found: {old_path}")
    os.rename(old_path, new_path)
    return new_path


def get_file_size(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)
