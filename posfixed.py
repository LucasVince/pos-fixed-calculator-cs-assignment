from stack import stack

def posFixedCalc(expression):
    try:
        sOperations = stack(10)
        lastStop = 0

        for i in range(len(expression)):
            if expression[i] == '.':
                sOperations.push(expression[lastStop:i])
                lastStop = i + 1

            if expression[i] in '+-*/':
                sOperations.push(expression[i])
                lastStop = i + 1

                # implement expression resolution later and external test file read

        # while not sOperations.isEmpty():
        #     print(sOperations.pull())

        return 0
    except TypeError:
        print(TypeError)
        return -2
    except:
        return -1
    
posFixedCalc("98765.76543.-54321.32109.-*")