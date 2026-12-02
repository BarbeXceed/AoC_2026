def run_program(input):
    path = "roygbv"

    res = 0
    ptr = 0
    occ = {}
    for elem in input:
        #Prep for P2
        if(elem not in occ):
            occ[elem] = 1
        else:
            occ[elem] += 1

        found = False
        while(not found):
            res += 1
            ptr = (ptr + 1 )% 6
            if(path[ptr] == elem):
                found = True
    
    return res, occ

def rearrange_program(map):
    res = ""
    for elem in ["r", "v", "b", "g", "y", "o"]:
        if elem in map:
            for i in range(map[elem]):
                res += elem

    return res



if __name__ == "__main__":
    with open("input", "r") as file:
        input = file.readline().strip()
    
    res, occ = run_program(input)
    print(f"Resulft for Part 1 : {res}")
    new_program = rearrange_program(occ)
    print(new_program)
    res, _ = run_program(new_program)
    print(f"Result for Part 2 : {res}")
