from posfixed import *

def runTest(inputFile, outputFile):
    with open(inputFile, 'r', encoding='utf-8') as input:
        with open(outputFile, "w", encoding="utf-8") as output:

            for l in input:
                expression = l.strip()

                if not expression:
                    continue

                result = posFixedCalc(expression)

                output.write(f'{result}\n')

if __name__ == "__main__":
    runTest('tests.txt', 'results.txt')
