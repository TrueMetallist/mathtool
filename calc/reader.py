
def readfil(filename):
    
    numbers = []
    with open(filename, 'r') as file:
        for line in file:
            cont = line.strip().split()
            for num in cont:
                if num.startswith('-'):
                    if num[1:].isdigit():
                        numbers.append(int(num))
                elif num.isdigit():
                    numbers.append(int(num))
                
    return numbers