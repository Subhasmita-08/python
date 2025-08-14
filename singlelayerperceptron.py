import numpy as np

# Step 1: Define the dataset
# 8 Training samples (features + labels)
X_train = np.array([
    [2.5, 3.1, 1.2],
    [1.2, 0.7, 3.8],
    [3.3, 4.5, 0.8],
    [0.8, 2.2, 1.5],
    [2.7, 3.0, 2.0],
    [3.5, 4.1, 0.5],
    [1.0, 1.1, 3.3],
    [2.0, 2.5, 2.5]
])

y_train = np.array([1, 0, 1, 0, 1, 1, 0, 1])

# 5 Validation samples
X_val = np.array([
    [2.0, 2.8, 1.0],
    [1.5, 1.2, 3.0],
    [3.0, 3.8, 0.9],
    [0.9, 2.0, 1.3],
    [2.2, 2.7, 2.1]
])

y_val = np.array([1, 0, 1, 0, 1])

# Step 2: Initialize weights and bias
weights = np.zeros(3)  # Three features -> Three weights
bias = 0.0
learning_rate = 0.1
epochs = 10

# Step 3: Train the perceptron
for epoch in range(epochs):
    for i in range(len(X_train)):
        # Compute the weighted sum
        linear_output = np.dot(X_train[i], weights) + bias
        prediction = 1 if linear_output >= 0 else 0
        
        # Update weights and bias if the prediction is wrong
        error = y_train[i] - prediction
        weights += learning_rate * error * X_train[i]
        bias += learning_rate * error

# Step 4: Validate the model
correct_predictions = 0
for i in range(len(X_val)):
    linear_output = np.dot(X_val[i], weights) + bias
    prediction = 1 if linear_output >= 0 else 0
    if prediction == y_val[i]:
        correct_predictions += 1

accuracy = correct_predictions / len(y_val)
print(f"Validation Accuracy: {accuracy * 100:.2f}%")
