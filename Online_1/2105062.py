import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple

INF = 8

def plot(
        signal, 
        title=None, 
        y_range=(-1, 3), 
        figsize = (8, 3),
        x_label='n (Time Index)',
        y_label='x[n]',
        saveTo=None
    ):
    plt.figure(figsize=figsize)
    plt.xticks(np.arange(-INF, INF + 1, 1))
    
    y_range = (y_range[0], max(np.max(signal), y_range[1]) + 1)
    # set y range of 
    plt.ylim(*y_range)
    plt.stem(np.arange(-INF, INF + 1, 1), signal)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    if saveTo is not None:
        plt.savefig(saveTo)
    # plt.show()

def init_signal():
    return np.zeros(2 * INF + 1)


def time_scale_signal(x : np.ndarray, k : int) -> np.ndarray:
    # implement this function
    if(k==1):
        return x
    a=np.zeros(len(x))
    scale= np.linspace(-INF,INF,2*INF+1)
    #print(scale)
    i=0
    while(i<2*INF+1):
        if(abs(scale[i])%k==0):
            a[i]=x[int(scale[i]/3)+INF]
        i=i+1
    return a
 
    

    

def time_scale_signal_interpolate(x : np.ndarray, k : int) -> np.ndarray:
    # implement this function

    if(k==1):
        return x
    b=time_scale_signal(x,k)
    #scale= (np.linspace(-INF,INF,2*INF+1))/k
    
    a=[0]
    c=np.zeros(len(b))
    np.copyto(b,c)
    i=0
    while(i<2*INF+1):
        if(b[i]!=0):
           a.append(b[i])
        i=i+1
    i=0
    j=1
    while(i<2*INF+1):
        if(b[i]==0):
            c[i]=(a[j-1]+a[j])/2.0
        else:
            j+=1

        i=i+1

    return c
    

    
    


def main():
    img_root = '.'
    signal = init_signal()
    signal[INF] = 1
    signal[INF+1] = .5
    signal[INF-1] = 2
    signal[INF + 2] = 1
    signal[INF - 2] = .5

    plot(signal, title='Original Signal(x[n])', saveTo=f'{img_root}/x[n].png')
    plot(time_scale_signal(signal, 3), title='x[n/3]', saveTo=f'{img_root}/x[n divided by 3].png')
    plot(time_scale_signal(signal, 1), title='x[n/1]', saveTo=f'{img_root}/x[n divided by 1].png')
    plot(time_scale_signal_interpolate(signal, 3), title='x[n/3] with interpolation', saveTo=f'{img_root}/x[n divided by 3]_with_interpolation.png')
    plot(time_scale_signal_interpolate(signal, 1), title='x[n/1] with interpolation', saveTo=f'{img_root}/x[n divided by 1]_with_interpolation.png')

main()
