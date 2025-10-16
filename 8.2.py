def head(filename, linenum, newfile):
    lines = []
    with open(filename, "r") as file:
        for i in range(linenum):
            line = file.readline()
            if not line:
                break
            lines.append(line)

with open(newfile, "w") as f:
    f.writelines(lines)