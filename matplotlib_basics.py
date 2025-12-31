import matplotlib.pyplot as plt
import numpy as np

# Example 1: Line Plot
def line_plot():
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='sin(x)')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.title('Sine Wave')
    plt.grid(True)
    plt.legend()
    plt.savefig('sine_wave.png')
    plt.show()

# Example 2: Bar Chart
def bar_chart():
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    
    plt.figure(figsize=(8, 6))
    plt.bar(categories, values, color='skyblue')
    plt.xlabel('Categories')
    plt.ylabel('Values')
    plt.title('Bar Chart Example')
    plt.show()

# Example 3: Scatter Plot
def scatter_plot():
    x = np.random.rand(50) * 100
    y = np.random.rand(50) * 100
    colors = np.random.rand(50)
    sizes = np.random.rand(50) * 1000
    
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y, c=colors, s=sizes, alpha=0.5, cmap='viridis')
    plt.colorbar()
    plt.xlabel('X values')
    plt.ylabel('Y values')
    plt.title('Scatter Plot with Random Data')
    plt.show()

# Example 4: Multiple Subplots
def subplots_demo():
    x = np.linspace(0, 2*np.pi, 100)
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    axes[0, 0].plot(x, np.sin(x))
    axes[0, 0].set_title('Sine')
    
    axes[0, 1].plot(x, np.cos(x), 'r')
    axes[0, 1].set_title('Cosine')
    
    axes[1, 0].plot(x, np.tan(x))
    axes[1, 0].set_title('Tangent')
    axes[1, 0].set_ylim(-5, 5)
    
    axes[1, 1].plot(x, np.exp(x/5))
    axes[1, 1].set_title('Exponential')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    print("Running matplotlib examples...")
    line_plot()
    print("Line plot created!")
    # Uncomment to run other examples:
    # bar_chart()
    # scatter_plot()
    # subplots_demo()
