import json
import csv


def count_lines(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return len(f.readlines())


def count_words(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    return len(content.split())


def find_replace(filepath, find_str, replace_str):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    new_content = content.replace(find_str, replace_str)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    return content.count(find_str)


def read_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def read_csv(filepath):
    with open(filepath, 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)
