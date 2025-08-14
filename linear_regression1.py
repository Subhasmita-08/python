import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
def compute_gradient(x, y, w, b):
    m = x.shape[0]
    dj_dw = 0
    dj_db = 0
    for i in range(m):
        f_wb = w * x[i] + b
        dj_dw_i = (f_wb - y[i]) * x[i]
        dj_db_i = f_wb - y[i]
        dj_dw += dj_dw_i
        dj_db += dj_db_i
    dj_dw /= m
    dj_db /= m
    return dj_dw, dj_db
def gradient_descent(x, y, w_i, b_i, alpha, num_iters):
    w = w_i
    b = b_i
    history = [] 
    for i in range(num_iters):
        dj_dw, dj_db = compute_gradient(x, y, w, b)
        w -= alpha * dj_dw
        b -= alpha * dj_db
        if i % 100 == 0: 
            history.append((w, b))
    return w, b, history
data = pd.read_csv("1513243697499_city_population_vs_profit.csv")  
x = data['Population of city (10000)'].values  
y = data['Profit of restaurants ($10K)'].values  
w_i = 0  
b_i = 0  
alpha = 0.01 
num_iters = 100
w, b, history = gradient_descent(x, y, w_i, b_i, alpha, num_iters)
y_p = w * x + b
plt.figure(figsize=(12, 6))
plt.scatter(x, y, color='blue', label='Actual Data')
plt.plot(x, y_p, color='red', label='Final Regression Line')
for i, (w_temp, b_temp) in enumerate(history):
    y_temp = w_temp * x + b_temp
    plt.plot(x, y_temp, color='gray', alpha=0.3, label=f'Iteration {i * 100}' if i == 0 else None)
plt.title("Linear Regression with Gradient Descent")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()
print(f"Final Slope (w): {w}")
print(f"Final Intercept (b): {b}")





import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
def softmax(z):
    exp_z = np.exp(z - np.max(z, axis=1, keepdims=True))
    return exp_z / np.sum(exp_z, axis=1, keepdims=True)
def compute_gradient(X, y, w, b):
    m = X.shape[0]
    z = np.dot(X, w) + b
    y_p = softmax(z)
    error = y_p - y
    dj_dw = np.dot(X.T, error) / m
    dj_db = np.sum(error, axis=0) / m
    return dj_dw, dj_db
def gradient_descent(X, y, w_i, b_i, alpha, num_iters):
    w = w_i
    b = b_i
    history = []
    for i in range(num_iters):
        dj_dw, dj_db = compute_gradient(X, y, w, b)
        w -= alpha * dj_dw
        b -= alpha * dj_db
        if i % 100 == 0:
            history.append((w.copy(), b))
    return w, b, history
data = pd.read_csv("iris.csv")
X = data[['sepal.length', 'sepal.width', 'petal.length', 'petal.width']].values
y = pd.get_dummies(data['variety']).values
X = (X - np.mean(X, axis=0)) / np.std(X, axis=0)
w_i = np.zeros((X.shape[1], y.shape[1]))
b_i = np.zeros(y.shape[1])
alpha = 0.01
num_iters = 10000
w, b, history = gradient_descent(X, y, w_i, b_i, alpha, num_iters)
z = np.dot(X, w) + b
y_p = np.argmax(softmax(z), axis=1)
y_actual = np.argmax(y, axis=1)
accuracy = np.mean(y_p == y_actual)
print(f"Model Accuracy: {accuracy * 100:.2f}%")
