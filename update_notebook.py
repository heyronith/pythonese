import json

def update_notebook():
    notebook_path = '/Users/ronny/Desktop/Pythonese/LR_From_Scratch_.ipynb'
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    new_source_1 = [
        "### Intuition Behind Linear Regression\n",
        "\n",
        "**Plain-English Explanation**\n",
        "Imagine you want to guess the price of a house, and you know that bigger houses usually cost more. If you plot house sizes against their prices on a graph, you'll see a clear trend. Linear regression is simply drawing the best possible straight line through those points so you can predict the price of any new house.\n",
        "\n",
        "**Real-World Analogy**\n",
        "Think of it like stretching a rubber band through a scatter of pushpins on a board. You want the rubber band to sit as close to all the pins as possible.\n",
        "\n",
        "### The Hypothesis (The Prediction Rule)\n",
        "In basic math, a straight line is written as $y = mx + b$. In machine learning, we use slightly different letters, but it means the exact same thing! Our prediction (we call it $\\hat{y}$ or hypothesis $h(X)$) is calculated like this:\n",
        "\n",
        "$$ \\hat{y} = XW + b $$\n",
        "\n",
        "- **$X$ (The Input)**: This is what we know (e.g., the size of the house). In code, this is a matrix where rows are samples and columns are features.\n",
        "- **$W$ (The Weight)**: This is the slope (like $m$). It tells us how much the price goes up for every extra square foot.\n",
        "- **$b$ (The Bias)**: This is the starting point (like the y-intercept). It's the base price of a house even if the size is 0.\n",
        "\n",
        "### Mean Squared Error (MSE) Cost Function\n",
        "How do we know if our line is good? We measure the mistakes it makes! For every house, we look at:\n",
        "`Mistake = (Our Prediction) - (Actual Price)`\n",
        "\n",
        "Since some mistakes are positive (we guessed too high) and some are negative (we guessed too low), we **square** them to make them all positive. Then, we find the average of all these squared mistakes.\n",
        "\n",
        "$$ J(W, b) = \\frac{1}{2m} \\sum_{i=1}^{m} (\\hat{y}^{(i)} - y^{(i)})^2 $$\n",
        "\n",
        "- **$m$**: The total number of houses (training examples).\n",
        "- **$\\frac{1}{2}$**: A math trick! When we take the derivative later, the squared exponent $2$ will drop down and cancel out the $\\frac{1}{2}$, making the math cleaner.\n",
        "\n",
        "The goal is to find the $W$ and $b$ that make this Cost Function $J$ as close to 0 as possible."
    ]

    new_source_2 = [
        "### Gradient Descent Derivation\n",
        "\n",
        "**Plain-English Explanation**\n",
        "Gradient descent is how we find the best $W$ and $b$. Imagine you are blindfolded on a bumpy mountain, and you want to reach the bottom (where the cost is zero). You feel the slope under your feet. If it tilts down to the right, you step right. You repeat this until it's flat!\n",
        "\n",
        "In math, \"feeling the slope\" means taking the **derivative** (or gradient) of the cost function.\n",
        "\n",
        "### Step-by-Step Gradient Derivation\n",
        "To find which way is \"down\", we compute the partial derivatives of our cost function $J$ with respect to our weight $W$ and bias $b$.\n",
        "\n",
        "**1. Gradient with respect to Weight ($W$):**\n",
        "Let's apply the chain rule. Remember: $\\hat{y}^{(i)} = Wx^{(i)} + b$. \n",
        "First, take the derivative of the outer square:\n",
        "$$ 2 \\cdot \\frac{1}{2m} \\sum (\\hat{y}^{(i)} - y^{(i)}) $$\n",
        "*(Notice how the $2$ and the $\\frac{1}{2}$ cancel out nicely!)*\n",
        "\n",
        "Next, take the derivative of the inside $(\\hat{y}^{(i)} - y^{(i)})$ with respect to $W$. Since $\\hat{y}^{(i)} = Wx^{(i)} + b$, the derivative with respect to $W$ is just $x^{(i)}$.\n",
        "\n",
        "Multiply them together to get the gradient for a single weight:\n",
        "$$ \\frac{\\partial J}{\\partial W} = \\frac{1}{m} \\sum_{i=1}^{m} (\\hat{y}^{(i)} - y^{(i)}) x^{(i)} $$\n",
        "\n",
        "In **vectorized form** (which we use in NumPy so we don't have to write slow `for` loops), it looks like this:\n",
        "$$ dW = \\frac{1}{m} X^T (\\hat{Y} - Y) $$\n",
        "\n",
        "**2. Gradient with respect to Bias ($b$):**\n",
        "The steps are exactly the same! The derivative of the outer square is the same. The derivative of the inside with respect to $b$ is just $1$ (since $b$ is by itself).\n",
        "$$ db = \\frac{\\partial J}{\\partial b} = \\frac{1}{m} \\sum_{i=1}^{m} (\\hat{y}^{(i)} - y^{(i)}) $$\n",
        "\n",
        "### The Update Rule (Taking the Step)\n",
        "Now we know which way is uphill. We want to go downhill, so we subtract the gradient. We use a **learning rate $\\alpha$** (alpha) to decide how big of a step to take.\n",
        "\n",
        "$$ W = W - \\alpha \\cdot dW $$\n",
        "$$ b = b - \\alpha \\cdot db $$\n",
        "\n",
        "**Common Mistake**: \n",
        "If the learning rate $\\alpha$ is too big, you will take giant steps and bounce right over the valley, and your cost will explode to infinity! If it is too small, it will take a very long time to reach the bottom."
    ]

    # Assigning to the specific cells identified by view_file
    nb['cells'][1]['source'] = new_source_1
    nb['cells'][3]['source'] = new_source_2

    # Clear out the intermediate header cell which is now redundant
    nb['cells'][2]['source'] = []

    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
        f.write('\n')

if __name__ == '__main__':
    update_notebook()
