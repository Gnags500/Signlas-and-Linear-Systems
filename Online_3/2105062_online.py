import numpy as np
import matplotlib.pyplot as plt



# Define the interval and function and generate appropriate x values and y values
def parabolic_function(x):
    y= np.where(np.abs(x) <= 3, x**2, 0)
    
    return y

def sqr(x):
    return x**2
    

# def triangular_function(x):
#     return np.where(np.abs(x) <= 2, 1 - np.abs(x) / 2, 0)

# def sawtooth_function(x):
#     return np.where(np.abs(x) <= 2, (x + 2) / 4, 0)

# def rectangular_function(x):
#     return np.where(np.abs(x) <= 2, 1, 0)

x_values = np.linspace(-10, 10, 10000)
y_values=parabolic_function(x_values)

plt.figure(figsize=(12, 4))
plt.plot(x_values, y_values, label="Original y = x^2")
plt.title("Original Function (y = x^2)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()


# Define the sampled times and frequencies
sampled_times = x_values
frequencies =np.linspace(-6,6,10000)

# Fourier Transform 
def fourier_transform(signal, frequencies, sampled_times):
    num_freqs = len(frequencies)
    ft_result_real = np.zeros(num_freqs)
    ft_result_imag = np.zeros(num_freqs)
    
    # Store the fourier transform results for each frequency. Handle the real and imaginary parts separately
    # use trapezoidal integration to calculate the real and imaginary parts of the FT
    
    
    for i in range(num_freqs):
        exp_factor = 2 * np.pi * frequencies[i] * sampled_times
        ft_result_real[i] = np.trapz(signal * np.cos(exp_factor), sampled_times)
        ft_result_imag[i] = np.trapz(signal * np.sin(exp_factor), sampled_times)
    

    return ft_result_real, ft_result_imag

# Apply FT to the sampled data
ft_data = fourier_transform(y_values, frequencies, sampled_times)

plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
plt.title("Frequency Spectrum of y = x^2")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()


# Inverse Fourier Transform 
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    n = len(sampled_times)
    reconstructed_signal = np.zeros(n)
    # Reconstruct the signal by summing over all frequencies for each time in sampled_times.
    # use trapezoidal integration to calculate the real part
    # You have to return only the real part of the reconstructed signal   
    ft_real, ft_imag = ft_signal
    for i in range(n):
        sum_real = np.trapz(ft_real * np.cos(2 * np.pi * frequencies * sampled_times[i]) +
                            ft_imag * np.sin(2 * np.pi * frequencies * sampled_times[i]), frequencies)
        reconstructed_signal[i] = sum_real
    
    
    return reconstructed_signal

# Reconstruct the signal from the FT data
reconstructed_y_values = inverse_fourier_transform(ft_data, frequencies, sampled_times)
# Plot the original and reconstructed functions for comparison
# plt.figure(figsize=(12, 4))
# plt.plot(x_values, y_values, label="Original y = x^2", color="blue")
# plt.plot(sampled_times, reconstructed_y_values, label="Reconstructed y = x^2", color="red", linestyle="--")
# plt.title("Original vs Reconstructed Function (y = x^2)")
# plt.xlabel("x")
# plt.ylabel("y")
# plt.legend()
# plt.show()

y2=np.trapz(y_values**2, sampled_times)
y3=np.trapz(ft_data[0]**2 + ft_data[1]**2, frequencies)
# plt.figure(figsize=(12, 4))
# plt.plot(x_values, y2, label="Original y = x^2")
# plt.title("f(t)**2")
# plt.xlabel("x")
# plt.ylabel("y")
# plt.legend()
# plt.show()
print("the value of integrating f(t)^2 is ", y2)


print("the value of integrating f(f)^2 is ", y3)


#y3=np.trapz(**2, sampled_times)


