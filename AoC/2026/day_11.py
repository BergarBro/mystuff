# import p_11_p

with open("i_11.txt","r") as file1 :
    with open("p_11_1.py", "w") as file2 :
        assembly_string = file1.readlines()
        item = 2026
        string = f"acc = {item}\n"
        # file2.write()
        for line in assembly_string :
            if line.find("if") != -1 :
                string += line[:-1] + " else acc\n"
            else :
                string += line
        string += "\nprint(acc)\n"
        file2.write(string)

exec(string)


with open("i_11.txt","r") as file1 :
    with open("p_11_2.py", "w") as file2 :
        assembly_string = file1.readlines()
        item = 2026
        string = f"acc = {item}\n"
        # file2.write()
        for line in assembly_string :
            if line.find("if") != -1 :
                string += line[:-1] + " else acc\n"
            else :
                string += line
        string += "\nprint(acc)\n"
        file2.write(string)

exec(string)