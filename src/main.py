import pandas as pd
import numpy as np
import os
import sys

# Add current directory to path to allow imports if run directly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from analysis import analyze_light_obscuration, analyze_microflow_imaging, compare_methods
from visualization import plot_particle_size_distribution

def generate_mock_data(filepath):
    """Generates mock data if it doesn't exist."""
    if not os.path.exists(filepath):
        print(f"Generating mock data at {filepath}...")
        data = {
            'sample_id': np.repeat(range(1, 6), 20),
            'method': np.tile(['LO', 'MFI'] * 10, 5),
            'size_um': np.random.lognormal(mean=1.0, sigma=0.5, size=100),
            'count': np.random.randint(10, 1000, size=100)
        }
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
        print("Mock data generated.")

def main():
    data_path = os.path.join(os.path.dirname(__file__), '../data/mock_data.csv')
    generate_mock_data(data_path)

    # Load data
    df = pd.read_csv(data_path)
    
    # Split data by method
    lo_data = df[df['method'] == 'LO']
    mfi_data = df[df['method'] == 'MFI']

    # Analyze
    lo_results = analyze_light_obscuration(data_path) # In a real scenario, we'd pass the data or path
    mfi_results = analyze_microflow_imaging(data_path)

    # Visualize
    print("Visualizing LO data distribution...")
    # In a real scenario, we would plot the distribution of sizes weighted by counts or similar
    # Here we just plot the 'size_um' column as a demo
    plot_particle_size_distribution(lo_data['size_um'], title="Light Obscuration - Particle Size Distribution")

    print("Visualizing MFI data distribution...")
    plot_particle_size_distribution(mfi_data['size_um'], title="Microflow Imaging - Particle Size Distribution")

if __name__ == "__main__":
    main()
