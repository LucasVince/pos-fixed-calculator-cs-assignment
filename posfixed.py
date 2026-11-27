from stack import stack
import traceback

def posFixedCalc(expression):
    try:
        sOperations = stack(10)
        lastStop = 0
        finalResult = 0

        for i in range(len(expression)):
            if expression[i] == '.':
                sOperations.push(expression[lastStop:i])
                lastStop = i + 1

            if expression[i] in '+-*/':
                lastStop = i + 1

                operator = expression[i]
                b = int(sOperations.pull())
                a = int(sOperations.pull())

                result = 0

                match operator:
                    case '+':
                        result = a + b
                    case '-':
                        result = a - b
                    case '*':
                        result = a * b
                    case '/':
                        result = a / b

                sOperations.push(result)

                finalResult = result

        return finalResult
    except TypeError as tErr:
        tb = traceback.extract_tb(tErr.__traceback__)\

        print("Type:", type(tErr).__name__)
        print("Message:", str(tErr))
        print("Line:", tb[-1].lineno)
        print("Function:", tb[-1].name)

        return -2
    except Exception as err:
        tb = traceback.extract_tb(err.__traceback__)\
        
        print("Type:", type(err).__name__)
        print("Message:", str(err))
        print("Line:", tb[-1].lineno)
        print("Function:", tb[-1].name)

        return -1
