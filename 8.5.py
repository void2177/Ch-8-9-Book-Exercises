forbiddenpales = ["pale", "pales", "paled", "paleness", "pallor"]
count = 0
def pale(filename, linenum, newfile):
    with open(filename, "r") as file:
        for i in range(linenum):
            line = file.readline()
            for word in forbiddenpales:
                if word in line:
                    count += 1
            if not line:
                break
            lines.append(line)

with open(newfile, "w") as f:
    f.writelines(lines)

##Honestly I was struggling with this part and didn't want to just have AI write my answer.
##But I tried to get close to what I think the code would be realistically.