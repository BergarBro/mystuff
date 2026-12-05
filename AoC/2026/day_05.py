import regex as re

def process(input, button, values) :
    if re.match(r'\[\]',button) : # Do nothing
        new_value = input
    elif re.match(r'\[.\]',button) : # Append
        new_value = input*10 + int(values[0])
    elif re.match(r'\[\*.\]',button) : # Times
        new_value = input * int(values[0])
    elif re.match(r'\[/.\]',button) : # Divide
        new_value = int(input / int(values[0]))
    elif re.match(r'\[.->.\]',button) : # Replace
        new_value = int(str(input).replace(values[0],values[1]))
    elif re.match(r'\[oct\]',button) : # Oct
        new_value = int(str(oct(input))[2:])
    elif re.match(r'\[bksp\]',button) : # Backspace
        if len(str(input)) == 1 :
            new_value = 0
        else :
            new_value = int(str(input)[:-1])
    else :
        print("ERROR!")

    if len(str(new_value)) > 4 :
        return input
    return new_value

def find_values(input) :
    return re.findall(r'(?=.+)\d(?=.+)',input)

with open("i_05","r") as file :
    line = file.readline()
    buttons = line.split(" ")
    buttons.append("[]")
    values = set()
    start_value = 0
    for button1 in buttons :
        for button2 in buttons :
            for button3 in buttons :
                value1 = process(start_value,button1,find_values(button1))
                value2 = process(value1,button2,find_values(button2))
                value3 = process(value2,button3,find_values(button3))
                values.add(value3)

print(sum(values))

def recurcive(values, input, buttons) :
    new_set = set()
    new_set.add(input)
    if not values.issuperset(new_set) :
        values.add(input)
        for button in buttons :
            if not (re.match(r'\[.\]',button) and len(str(input)) > 4) :
                recurcive(values, process(input, button, find_values(button)), buttons)


with open("i_05","r") as file :
    line = file.readline()
    buttons = line.split(" ")
    # buttons.append("[]")
    start_value = 0
    old_values = set()
    new_values = set()
    new_values.add(0)
    while new_values.difference(old_values) != set() :
        print(len(new_values.difference(old_values)))
        old_values = new_values.copy()
        for value in old_values :
            for button in buttons :
                new_values.add(process(value, button, find_values(button)))

        # print(new_values)
        # print(old_values)

    # recurcive(values, start_value, buttons)
    # for value in values :
    #     print(value)
    

print(sum(new_values))

print(sum(range(10000)))