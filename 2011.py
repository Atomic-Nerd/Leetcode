
def finalValueAfterOperations(operations):
    val = 0 

    for operation in operations:
        if "+" in operation:
            val += 1
        else:
            val -= 1

    return val

print (finalValueAfterOperations(["--X","X++","X++"]))

#testing this commit