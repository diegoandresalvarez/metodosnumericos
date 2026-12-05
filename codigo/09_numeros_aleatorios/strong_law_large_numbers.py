import matplotlib.pyplot as plt
import numpy as np

# Set parameters
rng = np.random.default_rng(42)
n_trials = 10000
n_paths = 5
num_of_trials = np.arange(1, n_trials + 1)

# Generate samples for both distributions
# Exponential: Finite mean = 1.0 (SLLN holds)
# Cauchy: Undefined mean / infinite variance (SLLN fails)
expon_samples = rng.exponential(scale=1.0, size=(n_trials, n_paths))
cauch_samples = rng.standard_cauchy(       size=(n_trials, n_paths))

# Compute running averages for both distributions
expon_running_avg = np.cumsum(expon_samples, axis=0)/num_of_trials[:, np.newaxis]
cauch_running_avg = np.cumsum(cauch_samples, axis=0)/num_of_trials[:, np.newaxis]

# Create side-by-side plots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 8))

# Plot 1: Exponential (Convergence)
ax1.semilogx(num_of_trials, expon_running_avg)
ax1.axhline(1.0, color='black', linestyle='--', linewidth=2, label='True Mean (1.0)')
ax1.set_ylim(0, 2.5)
ax1.set_title('SLLN holds: Exponential distribution')
ax1.set_xlabel('Number of trials (log scale)')
ax1.set_ylabel('Running sample mean')
ax1.legend()
ax1.grid(True, which='both')

# Plot 2: Cauchy (Non-Convergence)
ax2.semilogx(num_of_trials, cauch_running_avg)
ax2.axhline(0.0, color='black', linestyle='--', linewidth=2, label='Median (0.0)')
ax2.set_ylim(-10, 10)
ax2.set_title('SLLN fails: Cauchy distribution')
ax2.set_xlabel('Number of trials (log scale)')
ax2.set_ylabel('Running sample mean')
ax2.legend()
ax2.grid(True, which='both')

plt.tight_layout()
plt.show()
