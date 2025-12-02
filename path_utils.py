import os


def join_path(*parts):
    return os.path.join(*parts)


def get_extension(filepath):
    _, ext = os.path.splitext(filepath)
    return ext


def get_filename(filepath):
    return os.path.basename(filepath)


def exists(filepath):
    return os.path.exists(filepath)


def create_directory(dirpath):
    if os.path.exists(dirpath):
        return False
    os.makedirs(dirpath)
    return True


def list_files(dirpath, extension=None):
    if not os.path.isdir(dirpath):
        raise NotADirectoryError(f"Not a directory: {dirpath}")
    files = os.listdir(dirpath)
    if extension:
        files = [f for f in files if f.endswith(extension)]
    return files
