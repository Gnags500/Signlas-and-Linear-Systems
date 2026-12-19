import numpy as np
import matplotlib.pyplot as plt

class DiscreteSignal:
    def __init__(self, INF):
        self.INF = INF
        self.values = np.zeros(2 * INF + 1)
    
    def set_value_at_time(self, time, value):
        if -self.INF <= time <= self.INF:
            self.values[time + self.INF] = value
        else:
            print("Invalid time")
    
    def shift_signal(self, shift):
        new_values = np.zeros(2 * self.INF + 1)
        if shift > 0:
            new_values[shift:] = self.values[:-shift]
        elif shift < 0:
            new_values[:shift] = self.values[-shift:]
        else:
            new_values = self.values
        newSignal = DiscreteSignal(self.INF)
        newSignal.values = new_values
        return newSignal

    def add(self, other):
        if isinstance(other, DiscreteSignal) and len(self.values) == len(other.values):
            new_values = self.values + other.values
            newSignal = DiscreteSignal(self.INF)
            newSignal.values = new_values
            return newSignal
        else:
            print("Invalid operation: other is not a DiscreteSignal or size mismatch")
            return None

    def multiply(self, other):
        if isinstance(other, DiscreteSignal) and len(self.values) == len(other.values):
            new_values = self.values * other.values
            newSignal = DiscreteSignal(self.INF)
            newSignal.values = new_values
            return newSignal
        else:
            print("Invalid operation: other is not a DiscreteSignal or size mismatch")
            return None
    
    def multiply_const_factor(self, scaler):
        new_values = self.values * scaler
        newSignal = DiscreteSignal(self.INF)
        newSignal.values = new_values
        return newSignal

    def plot(self, filename='discrete_signal.png'):
        time_indices = np.arange(-self.INF, self.INF + 1)
        plt.stem(time_indices, self.values)  
        plt.xlabel('Time index (n)')
        plt.ylabel('Signal value')
        plt.title('Discrete Signal')
        plt.grid(True)
        plt.savefig(filename)
        plt.close()

class DiscreteLTI:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response

    def linear_combination_of_impulses(self, input_signal):
        impulses = []
        for t in range(-input_signal.INF, input_signal.INF + 1):
            if input_signal.values[t + input_signal.INF] != 0:
                impulses.append((t, input_signal.values[t + input_signal.INF]))
        return impulses

    def output(self, input_signal):
        output_values = np.convolve(input_signal.values, self.impulse_response.values, mode='same')
        output_signal = DiscreteSignal(input_signal.INF)
        output_signal.values = output_values
        return output_signal

def discrete_signal_decomposition_plot(discrete_lti, discrete_signal):
    impulses_coeff=discrete_lti.linear_combination_of_impulses(discrete_signal)

    for impulse_coeff in impulses_coeff:
        temp_discrete=DiscreteSignal(discrete_signal.INF)
        temp_discrete.set_value_at_time(impulse_coeff[0],impulse_coeff[1])
        temp_discrete.plot(filename=f'./discrete_images/decompose_discrete_signal{impulse_coeff[0]}.png')

class ContinuousSignal:
    def __init__(self, func):
        self.func = func

    def shift(self, shift):
        def shifted_func(t):
            return self.func(t - shift)
        return ContinuousSignal(shifted_func)

    def add(self, other):
        def added_func(t):
            return self.func(t) + other.func(t)
        return ContinuousSignal(added_func)

    def multiply(self, other):
        def multiplied_func(t):
            return self.func(t) * other.func(t)
        return ContinuousSignal(multiplied_func)

    def multiply_const_factor(self, scaler):
        def multiplied_func(t):
            return self.func(t) * scaler
        return ContinuousSignal(multiplied_func)

    def plot(self, filename='continuous_signal.png'):
        t = np.linspace(-3, 3, 1000)
        plt.plot(t, self.func(t))
        plt.title("Continuous Signal")
        plt.xlabel("Time (t)")
        plt.ylabel("Amplitude")
        plt.grid(True)
        plt.savefig(filename)
        plt.close()

class ContinuousLTI:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response

    def linear_combination_of_impulses(self, input_signal, delta):
        impulses = []
        time_range = np.arange(-3, 3, delta)
        for t in time_range:
            impulses.append((t, input_signal.func(t) * delta))
        return impulses

    """def output_approx(self, input_signal, delta):
        impulses = self.linear_combination_of_impulses(input_signal, delta)
        output_values = np.zeros(100)  
        t_values = np.linspace(-3, 3, 100)  

        for impulse_time, coeff in impulses:
            shifted_response = self.impulse_response.func(t_values - impulse_time)
            output_values += coeff * shifted_response

        #output_signal = ContinuousSignal(lambda t: np.interp(t, t_values, output_values, left=0, right=0))
        return output_signal"""
    
    def output_approx(self, input_signal, delta):
        impulses = self.linear_combination_of_impulses(input_signal, delta)
        def output_func(t):
            result = 0
            for impulse_time, coeff in impulses:
                result += coeff * self.impulse_response.func(t - impulse_time)
            return result
        
        return ContinuousSignal(output_func)


def continuous_signal_decompostion_plot(continuous_lti, continuous_signal, delta):
    impulses_coeffs=continuous_lti.linear_combination_of_impulses(continuous_signal, delta)

    t=np.arange(-3,3,delta)
    for i in range(len(impulses_coeffs)):
       values=np.zeros(len(t))
       values[i]=impulses_coeffs[i][1]
       plt.figure(figsize=(8,3))
       plt.step(t,values,where='mid')
       plt.savefig(f'./continuous_images/cont_decompose_plot{impulses_coeffs[i][0]}.png')


    """def output_approx(self, input_signal, delta):
        impulses = self.linear_combination_of_impulses(input_signal, delta)
        
        # Define the piecewise output function
        def output_func(t):
          result = np.zeros_like(t)  # Initialize result array for each t
          for impulse_time, coeff in impulses:
        # Add contribution within each interval of delta
           within_interval = (t >= impulse_time) & (t < impulse_time + delta)
           result += within_interval * coeff * self.impulse_response.func(t - impulse_time)
           return result

        
        # Return as a ContinuousSignal for plotting
        return ContinuousSignal(output_func)"""
        
def main():
    price_list = list(map(int, input("Stock Prices: ").split()))
    n = int(input("Window size: "))
    
    
    dis1=DiscreteSignal(len(price_list)//2)
    for i in range(len(price_list)//2+1):
        dis1.set_value_at_time(i-dis1.INF,price_list[i])
        
    dis2=DiscreteSignal(n//2)
    for i in range(n+1):
        dis2.set_value_at_time(i-dis2.INF,(i+1)*2.0/(n+1))
        
    dislti=DiscreteLTI(dis2)
    
    
    
    wma = []
    
    
    

    # price_list = [1, 2, 3, 4, 5, 6, 7, 8]
    # n = 4

    # Please determine uma and wma.

    # Unweighted Moving Averages as a Python list
    uma = []

    # Weighted Moving Averages as a Python list
   

    # Print the two moving averages
    value=np.ones(n)
    dis4=DiscreteSignal(n//2)
    dis4.values=value
    
    dislti2=DiscreteLTI(dis4)
    
    dis5=dislti.output(dis1)
    
    
    dis3=dislti.output(dis1)
    for i in dis3.values:
        wma.append(i)
        
    dis5=dislti.output(dis1)
    for i in dis5.values:
      uma.append(i)
        
    
   
    print("Unweighted Moving Averages: " + ", ".join(f"{num:.2f}" for num in uma))
    print("Weighted Moving Averages:   " + ", ".join(f"{num:.2f}" for num in wma))
    

if __name__ == "__main__":
    main()
    
    """# Stock Market Prices as a Python List
price_list = list(map(int, input("Stock Prices: ").split()))
n = int(input("Window size: "))

# price_list = [1, 2, 3, 4, 5, 6, 7, 8]
# n = 4

# Please determine uma and wma.

# Unweighted Moving Averages as a Python list
uma = []

# Weighted Moving Averages as a Python list
wma = []

# Print the two moving averages
print("Unweighted Moving Averages: " + ", ".join(f"{num:.2f}" for num in uma))
print("Weighted Moving Averages:   " + ", ".join(f"{num:.2f}" for num in wma))"""
