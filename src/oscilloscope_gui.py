import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import time
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

RATE = 48000
CHUNK = int(RATE / 20)  # RATE / number of updates per second

def get_frequency_amplitude(data, rate):
    # Compute the FFT to get the frequency spectrum
    fft_data = np.fft.fft(data)
    fft_freqs = np.fft.fftfreq(len(fft_data), 1/rate)

    # Only keep the positive frequencies
    positive_freqs = fft_freqs[:len(fft_freqs)//2]
    positive_fft_data = np.abs(fft_data[:len(fft_data)//2])

    # Find the peak frequency and its amplitude
    peak_index = np.argmax(positive_fft_data)
    peak_freq = positive_freqs[peak_index]
    peak_amplitude = positive_fft_data[peak_index]

    return peak_freq, peak_amplitude

def soundplot(stream, ax, frequency_label, amplitude_label):
    t1 = time.time()
    data = np.frombuffer(stream.read(CHUNK), dtype=np.int16)
    ax.clear()
    ax.plot(data)
    ax.set_ylim(-15000, 15000)
    ax.set_xlim(0, CHUNK)
    plt.draw()

    # Calculate frequency and amplitude
    peak_freq, peak_amplitude = get_frequency_amplitude(data, RATE)

    # Update labels
    frequency_label.config(text=f"Frequency: {peak_freq:.2f} Hz")
    amplitude_label.config(text=f"Amplitude: {peak_amplitude:.2f}")

    print("took %.02f ms" % ((time.time() - t1) * 1000))

def update_plot():
    soundplot(stream, ax, frequency_label, amplitude_label)
    root.after(50, update_plot)  # Update every 50 ms

if __name__ == "__main__":
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=RATE, input=True,
                    frames_per_buffer=CHUNK)

    # Set up the GUI
    root = tk.Tk()
    root.title("Real-Time Audio Signal")

    frequency_label = ttk.Label(root, text="Frequency: ")
    frequency_label.pack()

    amplitude_label = ttk.Label(root, text="Amplitude: ")
    amplitude_label.pack()

    fig, ax = plt.subplots()
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack()

    # Start the plot update loop
    root.after(0, update_plot)

    try:
        root.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        stream.stop_stream()
        stream.close()
        p.terminate()
