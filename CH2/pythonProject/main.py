
import numpy as np
import matplotlib.pyplot as plt


    # Constants for a Twin-T notch filter circuit components
R = 10 * 1e3
R1 = 2*R  # Resistance in ohms
R2 = 2*R  # Resistance in ohms
R3 = R  # Resistance in ohms
C3 = (1/(100*np.pi*R))  # Capacitance in farads
C1 = C3/2  # Capacitance in farads
C2 = C3/2  # Capacitance in farads

std = 0.05
N = 10000

R1_samples = np.random.normal(R1, std*R1, N)
R2_samples = np.random.normal(R2, std*R2, N)
R3_samples = np.random.normal(R3, std*R3, N)
C1_samples = np.random.normal(C1, std*C1, N)
C2_samples = np.random.normal(C2, std*C2, N)
C3_samples = np.random.normal(C3, std*C3, N)

R1_samples = np.abs(R1_samples)
C1_samples = np.abs(C1_samples)
R2_samples = np.abs(R2_samples)
C2_samples = np.abs(C2_samples)
R3_samples = np.abs(R3_samples)
C3_samples = np.abs(C3_samples)

# Derived constants from the problem
A = R1_samples * R2_samples * R3_samples * C1_samples * C2_samples * C3_samples
B = R3_samples * C1_samples * C2_samples * (R1_samples + R2_samples)
C = R3_samples * (C1_samples + C2_samples)
D = (R1_samples * R3_samples) * (C1_samples * C2_samples + C2_samples * C3_samples + C3_samples * C1_samples) +\
    (R2_samples * C2_samples)\
    * (R3_samples * C1_samples + R1_samples * C3_samples)
E = C2_samples * (R1_samples + R2_samples + R3_samples) + R1_samples * C3_samples + R3_samples * C1_samples

# Frequency range for analysis (1 Hz to 1 kHz)
frequencies = np.linspace(1, 1000, 1000)
omega = 2 * np.pi * frequencies  # Angular frequency
fc_samples = []
attenuation = []
c=0
for i in range (N):
    # Calculate H(j omega) magnitude for each frequency
    numerator = A[i] * (1j * omega) ** 3 + B[i] * (1j * omega) ** 2 + C[i] * (1j * omega) + 1
    denominator = A[i] * (1j * omega) ** 3 + D[i] * (1j * omega) ** 2 + E[i] * (1j * omega) + 1
    H_magnitude = np.abs(numerator / denominator)
    # Calculate the 3dB cutoff frequency for each trial
    fNotch = np.argmin(H_magnitude)+1
    fc_samples.append(fNotch)
    if (fNotch<=51 and fNotch>=49):
        c = c+1
    attenuation.append(20 * np.log10(np.abs(H_magnitude[50])))
attenuationsfrequency = []
sample_frequencies = np.linspace(25, 100, 75)
frequency_step = sample_frequencies[1] - sample_frequencies[0]
for f in sample_frequencies:
    omega = 2 * np.pi * f
    numerator = A * (1j * omega) ** 3 + B * (1j * omega) ** 2 + C * (1j * omega) + 1
    denominator = A * (1j * omega) ** 3 + D * (1j * omega) ** 2 + E * (1j * omega) + 1
    H_magnitude = np.abs(numerator / denominator)
    attenuation_dB_samples = 20 * np.log10(np.abs(H_magnitude))
    attenuationsfrequency.append(attenuation_dB_samples)

plt.figure(figsize=(12, 6))
#plot the variation in each frequency
plt.boxplot(attenuationsfrequency, positions=sample_frequencies, widths=(frequency_step / 1))
plt.xlabel('Frequency (Hz)')
plt.ylabel('Attenuation =  (dB)')
plt.title('Box Plot of Attenuation vs Frequency (Reduced Samples)')
plt.grid(True)

#plot histogram frequency of notch
plt.figure(figsize=(12, 6))
if (c/N >0.95):
        plt.text(0.1, 0.1, 'more than 95% is in the [49, 51]Hz interval', fontsize=12)
        plt.figtext(.15, .8, "more than 95% is in the [49, 51]Hz interval")
plt.hist(fc_samples, bins=50, edgecolor='black')
plt.title('Distribution of Notch Frequency (fc)')
plt.xlabel('Notch (Hz)')
plt.ylabel('Number of Occurrences')
plt.grid(True)

#plot histogram
plt.figure(figsize=(10, 6))
plt.hist(attenuation, bins=50, edgecolor='black')
plt.title('Distribution of attenuation at the 50 Hz (fc)')
plt.xlabel('attenuation (dB)')
plt.ylabel('Number of Occurrences')
plt.grid(True)
plt.show()

