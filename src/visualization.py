import matplotlib.pyplot as plt
import seaborn as sns

def plot_particle_size_distribution(data, title="Particle Size Distribution"):
    """
    Plots particle size distribution.
    """
    plt.figure(figsize=(10, 6))
    sns.histplot(data, kde=True)
    plt.title(title)
    plt.xlabel("Size (µm)")
    plt.ylabel("Count")
    plt.show()
