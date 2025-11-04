PART2_NAMES = 'Lornloris,Iskarxith,Selkzor,Varinurath,Garquor,Jalkyr,Xaralnarith,Draithzeth,Eadparth,Oryiral,Ravophis,Sarnthyn,Tyraris,Thaldax,Havthel,Largalor,Thazzryn,Aeorgarath,Oronsor,Felnnar'
PART2_DIRECTIONS = 'L15,R9,L11,R15,L11,R8,L10,R17,L18,R19,L5,R17,L5,R18,L5,R10,L5,R7,L5,R5,L10,R13,L14,R6,L6,R7,L18,R15,L14'

PART3_NAMES = 'Toralar,Anorphor,Erasaris,Arakxith,Nysscion,Brivralis,Kynjoris,Drethvoran,Gaercoryx,Durnaris,Kronaxis,Ascalverax,Ildluth,Zarathcyth,Nythoryn,Nylindor,Fenwyris,Sornylor,Azgnar,Thymelor,Eldendar,Jalelor,Falgnaris,Arkzrak,Syldar,Kysaral,Nylkris,Bryngoril,Voraxmir,Nexnix'
PART3_DIRECTIONS = 'L37,R33,L34,R23,L14,R48,L16,R27,L31,R20,L29,R12,L46,R15,L34,R21,L40,R33,L34,R33,L5,R15,L5,R31,L5,R23,L5,R35,L5,R10,L5,R18,L5,R10,L5,R17,L5,R14,L5,R33,L21,R34,L35,R10,L14,R9,L28,R43,L41,R43,L45,R30,L28,R34,L39,R33,L35,R33,L14'

def get_names(name_string):
    return name_string.split(',')

def get_directions(direction_string):
    return [(x[0], int(x[1:])) for x in direction_string.split(',')]

def part_1():
    names = get_names(PART2_NAMES)
    directions = get_directions(PART2_DIRECTIONS)

    current_name_index = 0
    
    for direction in directions:
        if direction[0] == 'L':
            current_name_index = max(current_name_index - direction[1], 0)
        else:
            current_name_index = min(current_name_index + direction[1], len(names) - 1)
    return names[current_name_index]

def part_2():
    names = get_names(PART2_NAMES)
    directions = get_directions(PART2_DIRECTIONS)

    current_name_index = 0
    
    for direction in directions:
        if direction[0] == 'L':
            current_name_index =  (current_name_index - direction[1]) % len(names)
        else:
            current_name_index = (current_name_index + direction[1]) % len(names)
                                     
    return names[current_name_index]

def part_3():
    names = get_names(PART3_NAMES)
    directions = get_directions(PART3_DIRECTIONS)
    
    for direction in directions:
        current_name_index = 0
        if direction[0] == 'L':
            current_name_index =  (current_name_index - direction[1]) % len(names)
        else:
            current_name_index = (current_name_index + direction[1]) % len(names)
        start_name = names[0]
        new_name = names[current_name_index]
        names[0] = new_name
        names[current_name_index] = start_name
        
                                     
    return names[0]

print(part_3())
