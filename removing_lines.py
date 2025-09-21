file1 = open("removing_lines.txt", "r")
file2 = open("remove_lines2.txt" , "w")
for line in file1.readlines():
    if not (line.startswith("I")):
        print(line)
        file2.write(line)
file1.close()
file2.close()
