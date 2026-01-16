import json
import random

folders = ["test", "data", "backup", "demo", "logs", "output", "src", "docs"]
files = ["a.txt", "demo.txt", "data.csv", "image.png", "old.log", "report.pdf"]
paths = ["/home/user", "C:\\Users", "./data", "../backup"]
sizes = ["10MB", "20MB", "50MB", "100MB", "1GB"]
patterns = ["*.txt", "*.log", "*.csv"]

templates = {
    "LIST_FILES": [
        "list files",
        "show files",
        "display all files",
        "get list of files",
        "what files are here",
        "show me the files",
        "files in this folder"
    ],

    "LIST_FILES_LONG": [
        "list files with details",
        "show files with permissions",
        "display detailed file list",
        "list files in long format",
        "show file sizes and permissions"
    ],

    "SHOW_HIDDEN": [
        "show hidden files",
        "list hidden files",
        "display hidden files",
        "are there any hidden files",
        "show dot files"
    ],

    "PRINT_CWD": [
        "print current directory",
        "where am i",
        "show current folder",
        "current working directory",
        "tell me my location"
    ],

    "CHANGE_DIR": [
        "go to {path}",
        "change directory to {path}",
        "move to folder {path}",
        "navigate to {path}"
    ],

    "MAKE_DIR": [
        "create folder {name}",
        "make a directory named {name}",
        "create new directory {name}",
        "make folder {name}",
        "add a folder called {name}"
    ],

    "DELETE_FILE": [
        "delete file {file}",
        "remove file {file}",
        "erase file {file}",
        "delete the file named {file}",
        "remove {file}"
    ],

    "COPY_FILE": [
        "copy {file} to backup",
        "duplicate {file}",
        "copy file {file} to output",
        "make a copy of {file}"
    ],

    "MOVE_FILE": [
        "move {file} to backup",
        "relocate {file}",
        "move file {file} to data folder"
    ],

    "RENAME_FILE": [
        "rename {file} to new_{file}",
        "change name of {file}",
        "rename file {file}"
    ],

    "FIND_LARGE": [
        "find files larger than {size}",
        "show files bigger than {size}",
        "search for files greater than {size}",
        "list files over {size}",
        "find big files above {size}"
    ],

    "FIND_BY_NAME": [
        "find files named {pattern}",
        "search files matching {pattern}",
        "locate {pattern} files"
    ],

    "DISK_USAGE": [
        "check disk usage",
        "show disk space",
        "how much disk space is left",
        "display disk usage"
    ],

    "COUNT_FILES": [
        "count number of files",
        "how many files are there",
        "number of files in folder"
    ],

    "SHOW_DATE": [
        "show current date",
        "what is today's date",
        "display date"
    ]
}

dataset = []

for _ in range(3000):
    cmd = random.choice(list(templates.keys()))
    template = random.choice(templates[cmd])

    if cmd == "MAKE_DIR":
        name = random.choice(folders)
        text = template.format(name=name)
        out = f"MAKE_DIR name={name}"

    elif cmd == "DELETE_FILE":
        file = random.choice(files)
        text = template.format(file=file)
        out = f"DELETE_FILE name={file}"

    elif cmd in ["COPY_FILE", "MOVE_FILE", "RENAME_FILE"]:
        file = random.choice(files)
        dst = random.choice(folders)
        text = template.format(file=file)
        out = f"{cmd} src={file} dst={dst}"

    elif cmd == "CHANGE_DIR":
        path = random.choice(paths)
        text = template.format(path=path)
        out = f"CHANGE_DIR path={path}"

    elif cmd == "FIND_LARGE":
        size = random.choice(sizes)
        text = template.format(size=size)
        out = f"FIND_LARGE size={size}"

    elif cmd == "FIND_BY_NAME":
        pattern = random.choice(patterns)
        text = template.format(pattern=pattern)
        out = f"FIND_BY_NAME name={pattern}"

    else:
        text = template
        out = cmd

    dataset.append({
        "input": text,
        "output": out
    })

with open("data/commands.json", "w") as f:
    json.dump(dataset, f, indent=2)

print("Generated dataset size:", len(dataset))
