import numpy as np
import matplotlib.pyplot as plt
import time

def even_odd_decomposition(signal):
    even_indices = []  
    odd_indices = []   
    for i in range(len(signal)):
        if i % 2 == 0:  
            even_indices.append(signal[i])
        else:          
            odd_indices.append(signal[i])
    return even_indices, odd_indices

def DFT(signal):
    N = len(signal)
    dft_output = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            dft_output[k] += signal[n] * np.exp(-2j * np.pi * k * n / N)
    return dft_output

def IDFT(frequency_signal):
    N = len(frequency_signal)
    time_output = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            time_output[n] += frequency_signal[k] * np.exp(2j * np.pi * k * n / N)
        time_output[n]=time_output[n]/N
    return time_output 

def FFT(x):
    N = len(x)
    if N <= 1:
        return x  
    even_indices, odd_indices = even_odd_decomposition(x)
    even = FFT(even_indices)  
    odd = FFT(odd_indices)   
    result = [0] * N  
    T = [0] * (N // 2)
    for k in range(N // 2):
        twiddle = np.exp(-2j * np.pi * k / N)  
        T[k] = twiddle * odd[k]  
    for k in range(N // 2):
        result[k] = even[k] + T[k]  
        result[k + N // 2] = even[k] - T[k]  

    return result

def IFFT(X):
    N = len(X)
    X_conj = np.conj(X)  
    x = FFT(X_conj)  
    return np.conj(x) / N 

def measure_runtime():
    signal_sizes = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
    dft_times = []
    fft_times = []
    idft_times = []
    ifft_times = []

    for n in signal_sizes:

        signal = np.random.random(n)
        total=0  
        for _ in range(10):
            start_time = time.time()  
            DFT(signal)
            total=total+ time.time()-start_time
        dft_times.append(( total)/ 10)

        total=0
        for _ in range(10):
            start_time = time.time()
            FFT(signal)
            total=total+ time.time()-start_time
        fft_times.append(( total) / 10)

        dft_result = DFT(signal) 
        total=0 
        for _ in range(10):
            start_time = time.time()
            IDFT(dft_result)
            total=total+ time.time()-start_time
        idft_times.append(( total) / 10)

        fft_result = FFT(signal)
        total=0  
        for _ in range(10):
            start_time = time.time()
            IFFT(fft_result)
            total=total+ time.time()-start_time
        ifft_times.append(( total) / 10)


    plt.figure(figsize=(12, 8))
    plt.subplot(2, 1, 1)
    plt.plot(signal_sizes, dft_times, label="DFT (Naive)", marker='o', color='red')
    plt.plot(signal_sizes, fft_times, label="FFT (Optimized)", marker='o', color='blue')
    plt.xlabel("Signal Size (n)")
    plt.ylabel("Average Time (seconds)")
    plt.title("DFT vs FFT Runtime Comparison")
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 1, 2)
    plt.plot(signal_sizes, idft_times, label="IDFT (Naive)", marker='o', color='green')
    plt.plot(signal_sizes, ifft_times, label="IFFT (Optimized)", marker='o', color='orange')
    plt.xlabel("Signal Size (n)")
    plt.ylabel("Average Time (seconds)")
    plt.title("IDFT vs IFFT Runtime Comparison")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    measure_runtime()
