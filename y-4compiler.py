OPPCODES = {
    "Nopp": 0x00,
    "LDA": 0x01,
    "LDB": 0x02,
    "Str": 0x03,
    "Jump": 0x04,
    "IfJump": 0x05,
    "Halt": 0x06,
    "Out" : 0x07,
    "Add": 0x08,
    "Sub": 0x09,
    "NotA" : 0x0A,
    "NotB" : 0x0B,
    "XOR" : 0x0C,
    "AND" : 0x0D,
    "OR" : 0x0E,
    "LDN" : 0x0F,
}

clean_lines = []
raw_bytes = []
current_comand = []
current_instruction = ""
current_argument = ""
full_name = str(input("Please enter the name of your program: "))
name = full_name.split(".")[0]


with open(full_name, "r") as f:
    lines = f.readlines()

for line in lines:
    clean_lines.append(line.strip())

for i in range (len(clean_lines)):
    current_comand = clean_lines[i].split()

    current_instruction = OPPCODES.get(current_comand[0])
    current_argument = int(current_comand[1])

    raw_bytes.append(format(((current_instruction << 8) | current_argument), "012b"))


with open(f"{name}.bin", "w") as f:
    for command in raw_bytes:
        f.write(f"{command}\n")    