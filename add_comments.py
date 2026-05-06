import json

notebook_path = '/Users/ronny/Desktop/Pythonese/LR_From_Scratch_.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

new_code = """class LinearRegression:
    # "When we create a new LinearRegression model, set it up with these rules:"
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        # "Remember our step size (alpha) as learning_rate."
        self.learning_rate = learning_rate
        # "Remember how many steps down the mountain to take as n_iterations."
        self.n_iterations = n_iterations
        # "Set up a blank memory for our weights (the slope) to be filled later."
        self.weights = None
        # "Set up a blank memory for our bias (the starting point) to be filled later."
        self.bias = None
        # "Create an empty list to keep track of our mistakes (cost) at each step, so we can check if we are improving."
        self.cost_history = []

    # "This is where the learning happens! Take the inputs (X) and actual answers (y) and figure out the best line."
    def fit(self, X, y):
        # "Read the shape of X. 'n_samples' is the number of houses, 'n_features' is the number of things we know about each house."
        n_samples, n_features = X.shape
        # "Start our weights as a list of zeros, one zero for every feature."
        self.weights = np.zeros(n_features)
        # "Start our bias (y-intercept) at exactly zero."
        self.bias = 0

        # "Repeat this learning process for exactly the number of iterations we chose at the beginning."
        for _ in range(self.n_iterations):
            # "Make a guess for all houses using our current (possibly bad) weights and bias."
            y_predicted = self.predict(X)

            # Compute gradients
            # "Calculate how much to change the weights. This is: (1 / number of houses) * (Inputs multiplied by our mistakes)."
            dw = (1 / n_samples) * np.dot(X.T, (y_predicted - y))
            # "Calculate how much to change the bias. This is: (1 / number of houses) * (The sum of all our mistakes)."
            db = (1 / n_samples) * np.sum(y_predicted - y)

            # Update parameters
            # "Take a step downhill for the weights. Subtract (step size * slope direction) from the current weights."
            self.weights -= self.learning_rate * dw
            # "Take a step downhill for the bias. Subtract (step size * slope direction) from the current bias."
            self.bias -= self.learning_rate * db

            # Store cost
            # "Calculate how big our mistakes are right now using our compute_cost formula."
            cost = self.compute_cost(X, y)
            # "Save this mistake value in our history so we can plot it later."
            self.cost_history.append(cost)

    # "When asked to predict, use our current best weights and bias."
    def predict(self, X):
        # "Multiply our inputs (X) by our weights, then add the bias. This is exactly y = mx + b!"
        return np.dot(X, self.weights) + self.bias

    # "Calculate the Mean Squared Error (MSE)."
    def compute_cost(self, X, y):
        # "Find out how many houses (samples) we are looking at."
        n_samples = X.shape[0]
        # "Make a guess for all houses using the current weights."
        y_predicted = self.predict(X)
        # "The math formula: Average the squared mistakes, and multiply by 1/2 for clean math."
        cost = (1 / (2 * n_samples)) * np.sum((y_predicted - y) ** 2)
        # "Give back the final calculated cost."
        return cost

# Instantiate the model
# "Create a brand new LinearRegression model, telling it to take big steps (0.1) and walk 1000 times."
model = LinearRegression(learning_rate=0.1, n_iterations=1000)
# "Print a message to the screen to confirm our model is ready to learn!"
print("Linear Regression model instantiated successfully.")"""

# Replace the cell that contains 'class LinearRegression:'
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if "class LinearRegression:" in source and "def fit(self, X, y):" in source:
            # We reconstruct the source as a list of lines with newlines
            lines = new_code.split('\n')
            cell['source'] = [line + '\n' for line in lines[:-1]] + [lines[-1]]

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2)
    f.write('\n')
