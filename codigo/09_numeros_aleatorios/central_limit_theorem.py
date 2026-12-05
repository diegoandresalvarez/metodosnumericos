import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

# 1. Set parameters
rng = np.random.default_rng()
n_experiments = 10_000
sample_sizes = [1, 5, 20, 500]

# Theoretical properties of Exponential PDF (scale=1.0)
mu, sigma = 1.0, 1.0

# Set up a 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes = axes.flatten()

for idx, n_samples in enumerate(sample_sizes):
    ax = axes[idx]

    # Simulate drawing 'n' exponential samples across n_experiments
    samples = rng.exponential(scale=mu, size=(n_experiments, n_samples))
    sample_means = np.mean(samples, axis=1)  # (num_experiments, )

    # Plot histogram of the sample means
    ax.hist(sample_means, bins=50, density=True,
            edgecolor='black',
            label='Simulated Sample Means')

    # Overlay the theoretical Normal Distribution curve
    s = sigma/np.sqrt(n_samples)
    x = np.linspace(max(0, mu - 4*s), mu + 4*s, 200)
    ax.plot(x, norm.pdf(x, loc=mu, scale=s), linewidth=2.5, label='Normal PDF')

    # Formatting each subplot
    ax.set_title(f'Sample size n = {n_samples}')
    ax.set_xlabel('Sample mean')
    ax.set_ylabel('Density')
    ax.grid(linestyle=':')
    if idx == 0: ax.legend(loc='upper right')
plt.suptitle('Central limit theorem', fontsize=15)
plt.tight_layout()
plt.show()















