import scipy
from scipy import optimize

def loss(x):
    main = x[0]
    revenue = 10*main**2
    profit = revenue- 2*x
    return -profit

main = [2]
result = scipy.optimize.minimize(loss, main)

print("Did it work?", result.success)
print("Best:", result.x[0])
