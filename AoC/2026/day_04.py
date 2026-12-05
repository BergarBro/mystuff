

with open("i_04","r") as file :
    codes_ori = file.readlines()
    codes_ori = [code.strip("\n") for code in codes_ori]
    codes = []
    for i, code in enumerate(codes_ori) :
        while code[0] == "?" and len(code) > 1 :
            code = code[1:]
        while code[-1] == "?" and len(code) > 1 :
            code = code[:-1]
        codes.append(code)
    len_sum = 0
    patterns = []
    for i, code in enumerate(codes) :
        pattern = []
        patterns.append(pattern)
        if len(code) == 1 :
            len_sum += 1
            continue
        for i in range(len(code)) :
            pattern.clear()
            pattern += list(code[:i+1])
            wrong_pattern = False
            step = 0
            pattern_len = len(pattern)
            for c in code :
                if not (c == pattern[step] or c == "?") :
                    if pattern[step] == "?" :
                        pattern[step] = c
                        step = (step + 1) % pattern_len
                        continue
                    else :
                        wrong_pattern = True
                        break
                step = (step + 1) % pattern_len
            if not wrong_pattern :
                len_sum += len(pattern)
                # patterns[i] = pattern
                break


    print(len_sum)



with open("i_04","r") as file :
    codes_ori = file.readlines()
    codes_ori = [code.strip("\n") for code in codes_ori]
    codes = ["".join(codes_ori)]
    len_sum = 0
    patterns = []
    for i, code in enumerate(codes) :
        pattern = []
        patterns.append(pattern)
        if len(code) == 1 :
            len_sum += 1
            continue
        for i in range(len(code)) :
            pattern.clear()
            pattern += list(code[:i+1])
            wrong_pattern = False
            step = 0
            pattern_len = len(pattern)
            for c in code :
                if not (c == pattern[step] or c == "?") :
                    if pattern[step] == "?" :
                        pattern[step] = c
                        step = (step + 1) % pattern_len
                        continue
                    else :
                        wrong_pattern = True
                        break
                step = (step + 1) % pattern_len
            if not wrong_pattern :
                len_sum += len(pattern)
                # patterns[i] = pattern
                break


    print(len_sum)


