import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# Target PDF f(x): Gumbel (maximum type)
# https://en.wikipedia.org/wiki/Gumbel_distribution
def f(x, mu=0.0, beta=1.0):
    z = (x - mu)/beta
    return np.exp(-(z + np.exp(-z)))/beta

# Proposal PDF g(x): Laplace(mu, beta)
# https://en.wikipedia.org/wiki/Laplace_distribution
def g(x, mu=0.0, b=1.0):
    return np.exp(-np.abs(x - mu)/b)/(2*b)

def sample_g(n, mu=0.0, b=1.0):
    # Draw n samples from g by inverse transform.
    v = rng.uniform(-0.5, 0.5, n)
    return mu - b*np.sign(v)*np.log(1 - 2*np.abs(v))

# Acceptance-rejection sampler
def acceptance_rejection(f, g, sample_g, n):
    # Generate n samples from the PDF f(x) using ARM.
    # Returns:
    # samples : ndarray of shape (n,)
    # acc_rate : empirical acceptance rate
    samples = []
    n_trials = 0

    while len(samples) < n:
        n_trials += 1
        x = sample_g(1)                # 1. x ~ g(x)
        u = rng.uniform(0, 1)          # 2. u ~ U(0, 1)
        w = f(x)/(M*g(x))
        if u <= w:                     # 3. test
            # accept
            samples.append(x)

    acc_rate = len(samples)/n_trials
    return np.asarray(samples), acc_rate

mu, beta = 2.0, 1.5

# Bounding constant: f(x) <= M * g(x)
M = 2.0
xs = np.linspace(mu - 4*beta, mu + 10*beta, 500)
if np.any(f(xs, mu, beta) > M*g(xs, mu, beta)):
    print("Warning: The bound M is not valid.")

n = 100_000
samples, acc_rate = acceptance_rejection(lambda x: f(x, mu, beta),
                                         lambda x: g(x, mu, beta),
                                         lambda n: sample_g(n, mu, beta),
                                         n)

print(f"Empirical acceptance rate : {acc_rate:.3f} (theory: {1/M:.3f})")
print(f"Sample mean    : {samples.mean():.4f} (theory: {mu + beta*np.euler_gamma:.4f})")
print(f"Sample variance: {samples.var() :.4f} (theory: {(np.pi*beta)**2/6    :.4f})")

plt.hist(samples, bins=100, density=True, label="ARM samples")
plt.plot(xs, f(xs, mu, beta), "r", lw=2, label="f(x): Gumbel PDF")
plt.plot(xs, M*g(xs, mu, beta), "k--",   label="M·g(x)")
plt.legend()
plt.title("Acceptance-rejection sampling of a Gumbel PDF")
plt.show()
