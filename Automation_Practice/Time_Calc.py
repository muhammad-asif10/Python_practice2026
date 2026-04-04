import time

def calcProd():
    # Calculate the product of the first 100,000 numbers.
    product = 1
    for i in range(1, 10000):
        print(i)

startTime =  time.time()

prod = calcProd()
endTime = time.time()
print('Took %s seconds to calculate.' % (endTime - startTime))