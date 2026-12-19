import numpy as np
import matplotlib.pyplot as plt
n=50
samples = np.arange(n) 
sampling_rate=100
wave_velocity=8000



#use this function to generate signal_A and signal_B with a random shift
def generate_signals(frequency=5):

    noise_freqs = [15, 30, 45]  # Default noise frequencies in Hz

    amplitudes = [0.5, 0.3, 0.1]  # Default noise amplitudes
    noise_freqs2 = [10, 20, 40] 
    amplitudes2 = [0.3, 0.2, 0.1]
    
     # Discrete sample indices
    dt = 1 / sampling_rate  # Sampling interval in seconds
    time = samples * dt  # Time points corresponding to each sample

    # Original clean signal (sinusoidal)
    original_signal = np.sin(2 * np.pi * frequency * time)

    # Adding noise
    noise_for_sigal_A = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs, amplitudes))
    noise_for_sigal_B = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs2, amplitudes2))
    signal_A = original_signal + noise_for_sigal_A 
    noisy_signal_B = signal_A + noise_for_sigal_B

    # Applying random shift
    shift_samples = np.random.randint(-n // 2, n // 2)  # Random shift
    shift_samples=-3
    print(f"Shift Samples: {shift_samples}")
    signal_B = np.roll(noisy_signal_B, shift_samples)
    
    return signal_A, signal_B


def dft(signal):
    N = len(signal)
    dft_output = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            dft_output[k] += signal[n] * np.exp(-2j * np.pi * k * n / N)
    return dft_output


def idft(frequency_signal):
    N = len(frequency_signal)
    time_output = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            time_output[n] += frequency_signal[k] * np.exp(2j * np.pi * k * n / N)
        time_output[n]=time_output[n]/N
    return time_output 


def cross_correlation(signal_A, signal_B):
    dft_A = dft(signal_A)
    dft_B = dft(signal_B)
    conjugate_B = np.conjugate(dft_B)
    cross_corr_freq = dft_A * conjugate_B
    cross_corr_time = idft(cross_corr_freq)
    return np.real(cross_corr_time)


def find_lag_and_distance(cross_corr, sampling_rate, wave_velocity):
    lag_index = np.argmax(cross_corr)
    if lag_index > len(cross_corr) // 2:
        lag_index -= len(cross_corr)
    time_delay = lag_index / sampling_rate
    distance = abs(time_delay) * wave_velocity
    return lag_index, distance

def plot_signal_a(signal_A):
    plt.figure(figsize=(10, 6))
    plt.stem(samples, signal_A, linefmt='b-', markerfmt='bo', basefmt=" ", label="Signal A")
    plt.xlabel("Sample Index (n)")
    plt.ylabel("Amplitude")
    plt.title("Signal A (Discrete)")
    plt.legend()
    plt.grid()
    plt.show()

def plot_spectrum_a(dft_A):
    plt.figure(figsize=(10, 6))
    plt.stem(range(len(dft_A)), np.abs(dft_A), linefmt='b-', markerfmt='bo', basefmt=" ", label="Spectrum of Signal A")
    plt.xlabel("Frequency Index (k)")
    plt.ylabel("Magnitude")
    plt.title("Magnitude Spectrum of Signal A")
    plt.legend()
    plt.grid()
    plt.show()

def plot_signal_b(signal_B):
    plt.figure(figsize=(10, 6))
    plt.stem(samples, signal_B, linefmt='r-', markerfmt='ro', basefmt=" ", label="Signal B")
    plt.xlabel("Sample Index (n)")
    plt.ylabel("Amplitude")
    plt.title("Signal B (Discrete)")
    plt.legend()
    plt.grid()
    plt.show()

def plot_spectrum_b(dft_B):
    plt.figure(figsize=(10, 6))
    plt.stem(range(len(dft_B)), np.abs(dft_B), linefmt='r-', markerfmt='ro', basefmt=" ", label="Spectrum of Signal B")
    plt.xlabel("Frequency Index (k)")
    plt.ylabel("Magnitude")
    plt.title("Magnitude Spectrum of Signal B")
    plt.legend()
    plt.grid()
    plt.show()


def plot_cross_correlation(cross_corr):
    lags = np.arange(-len(cross_corr)//2, len(cross_corr)//2)
    plt.figure(figsize=(10, 6))
    plt.stem(lags, cross_corr, linefmt='g-', markerfmt='go', basefmt=" ", label="Cross-Correlation")
    plt.xlabel("Lag (samples)")
    plt.ylabel("Correlation")
    plt.title("Discrete Cross-Correlation")
    plt.legend()
    plt.grid()
    plt.show()


signal_A, signal_B = generate_signals()
plot_signal_a(signal_A)
dft_A = dft(signal_A) 
plot_spectrum_a(dft_A)
plot_signal_b(signal_B)
dft_B = dft(signal_B)  
plot_spectrum_b(dft_B)

cross_corr = cross_correlation(signal_A, signal_B)
plot_cross_correlation(cross_corr)

lag, distance = find_lag_and_distance(cross_corr, sampling_rate, wave_velocity)
print(f"Estimated Lag: {lag}")
print(f"Estimated Distance: {distance} meters")
