import matplotlib.pyplot as plt

# 1. Prepare data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 100]

# 2. Initialize figure and axes
fig, ax = plt.subplots()

# 3. Plot data and customize
ax.plot(x, y)
ax.set_title("Chart Title")
ax.set_xlabel("X-Axis Label")
ax.set_ylabel("Y-Axis Label")

# 4. Display plot
plt.show()
