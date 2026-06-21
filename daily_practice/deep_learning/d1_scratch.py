# dl_scratch.py
import numpy as np

# 1. Activation Functions
def relu(x):
    x = np.maximum(0,x)
    return x

def sigmoid(x):
    z = 1 / (1 + np.exp(-x))
    return z

# 2. Linear Layer Forward Pass
def linear_forward(X, W, b):
    Z = np.dot(X,W) + b
    return Z

# 3. Assemble the 2-Layer Network
# Input -> Layer 1 (Linear + ReLU) -> Layer 2 (Linear + Sigmoid) -> Output
def forward_pass(X, weights, biases):
    # --- Layer 1 ---
    # TODO: Calculate Z1 (linear step) using W1 and b1
    Z1 = linear_forward(X, weights["W1"], biases["b1"])
    # TODO: Calculate A1 (activation step) by passing Z1 through relu
    A1 = relu(Z1)

    # --- Layer 2 ---
    # TODO: Calculate Z2 (linear step) using W2 and b2
    Z2 = linear_forward(A1, weights["W2"], biases["b2"])
    # TODO: Calculate A2 (activation step) by passing Z2 through sigmoid
    A2 = sigmoid(Z2)
    
    return A2

# ================= TESTING YOUR CODE =================
if __name__ == "__main__":
    np.random.seed(42)
    
    # Let's say we have 3 samples, each with 4 features (batch_size=3, input_dim=4)
    X_test = np.array([
        [0.5, -0.2, 0.1, 0.8],
        [-0.1, 0.9, -0.5, 0.2],
        [0.3, 0.4, 0.7, -0.1]
    ])
    
    # Layer 1 has 5 hidden units (W1 shape: 4x5, b1 shape: 5)
    # Layer 2 has 1 output unit (W2 shape: 5x1, b2 shape: 1)
    weights = {
        'W1': np.random.randn(4, 5),
        'W2': np.random.randn(5, 1)
    }
    biases = {
        'b1': np.zeros((5,)),
        'b2': np.zeros((1,))
    }
    
    output = forward_pass(X_test, weights, biases)
    print("Output probabilities for the 3 samples:")
    print(output)
    
    # Expected output values with random.seed(42):
    # [ [0.55181966]
    #   [0.38096335]
    #   [0.44372545] ] (approximate, depending on your implementation)