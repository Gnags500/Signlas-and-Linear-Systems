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
    INF = int(input("Enter the value of INF: "))
    discrete_input = DiscreteSignal(INF)
    input_string = input("Enter numbers separated by spaces: ")
    number_list = [float(num) for num in input_string.split()]
    for i in range(len(number_list)):
        time = i - INF
        value = number_list[i]
        discrete_input.set_value_at_time(time, value)

    discrete_input.plot('./discrete_images/discrete_input.png')

    impulse_response = DiscreteSignal(INF)
    input_string = input("Enter impulse response input separated by spaces: ")
    number_list = [float(num) for num in input_string.split()]
    for i in range(len(number_list)):
        time = i - INF
        value = number_list[i]
        impulse_response.set_value_at_time(time, value)

    impulse_response.plot('./discrete_images/impulse_response_input.png')

    lti_system = DiscreteLTI(impulse_response)
    lti_system.output(discrete_input).plot('./discrete_images/output_discrete_signal.png')

    discrete_signal_decomposition_plot(lti_system,discrete_input)

    continuous_impulse_response = ContinuousSignal(lambda t: np.exp(-t) * (t >= 0))
    continuous_input = ContinuousSignal(lambda t: (1 - np.exp(-t)) * (t >= 0))

    lti_cont_system = ContinuousLTI(continuous_impulse_response)
    continuous_input.plot('./continuous_images/continuous_input_plot.png')
    continuous_impulse_response.plot('./continuous_images/continuous_input_plot.png')


    while(True):
        delta_str=(input("Enter the values of delta and 0 to end: "))
        delta=float(delta_str)
        if(delta==0):
            break
        approx_output = lti_cont_system.output_approx(continuous_input, delta)
        
        #approx_output.plot('./continuous_images/approx_output_plot_delta_equals_{delta_str}.png')
        approx_output.plot(f'./continuous_images/approx_output_plot_delta_equals_{delta}.png')

        continuous_signal_decompostion_plot(lti_cont_system,continuous_input,delta)

    

if __name__ == "__main__":
    main()
