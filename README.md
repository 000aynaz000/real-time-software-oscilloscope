# Real-Time Software Oscilloscope

A Python-based software oscilloscope developed for the Electrical Circuits course at Sharif University of Technology (June 2024). The project uses a computer's audio input as a signal acquisition interface, displays captured waveforms in real time, and includes a graphical interface with FFT-based frequency and spectral-amplitude estimates.

![Experimental setup](figures/experimental-setup.jpeg)

## Features

- Continuous mono audio acquisition with PyAudio and 16-bit PCM samples.
- Real-time waveform visualization with NumPy and Matplotlib.
- Experimental captures of sine, square, and triangle waveforms from a function generator.
- Tkinter GUI with an embedded Matplotlib plot and live frequency/amplitude labels.
- Dominant-frequency estimation using a discrete Fourier transform (FFT).

## Signal processing pipeline

```mermaid
flowchart LR
    A[Audio input] --> B[PyAudio stream]
    B --> C[NumPy int16 samples]
    C --> D[Waveform plot]
    C --> E[FFT magnitude]
    E --> F[Peak frequency and magnitude]
    D --> G[Tkinter GUI]
    F --> G
```

| Parameter | Value |
| --- | --- |
| Sampling rate | 48,000 samples/s |
| Audio channels | 1 |
| Sample format | Signed 16-bit PCM |
| Samples per block | 2,400 |
| Block duration | 50 ms |
| FFT bin spacing | 20 Hz |
| Nyquist frequency (theoretical) | 24 kHz |
| GUI callback delay | 50 ms, plus acquisition and rendering time |

The GUI computes the FFT of each captured block, retains its nonnegative-frequency half, and identifies the largest magnitude bin. Its frequency readout reports the corresponding bin frequency. The amplitude readout is the unnormalized FFT magnitude, not a calibrated voltage measurement. Actual usable bandwidth and input amplitude depend on the audio interface and its analog front end; the Nyquist limit is not a measured bandwidth specification.

## Experimental results

The original [project report](reports/report.pdf) documents the acquisition setup (pp. 6–7), waveform captures (pp. 2–4), audio-input limitations (p. 5), and the GUI extension (pp. 7–9). The following photographs are preserved from the submitted project.

| Sine | Triangle | Square |
| --- | --- | --- |
| ![Sine waveform](figures/waveform-07.jpeg) | ![Triangle waveform](figures/waveform-08.jpeg) | ![Square waveform](figures/waveform-06.jpeg) |

Additional captures are available in [figures](figures/), including examples of waveform distortion at larger signal levels.

### GUI extension

![GUI demonstration](figures/gui-demo.jpeg)

The GUI displays the captured waveform together with its dominant frequency and FFT peak magnitude. The original report also discusses the use of a reference oscilloscope for comparing the signal amplitudes.

## Repository structure

```text
src/
  oscilloscope.py             # Basic real-time plot
  oscilloscope_gui.py         # GUI and FFT estimation
figures/                      # Original experimental photographs
reports/report.pdf            # Original project report
source-screenshots/            # Original code screenshots
requirements.txt
```

## Running the project

Use Python with Tk support and a working audio input. The dependency list uses NumPy 1.x for compatibility with the basic version's binary `np.fromstring` call. PyAudio may require PortAudio development libraries on Linux.

```bash
python -m pip install -r requirements.txt
python src/oscilloscope.py
```

For the GUI version:

```bash
python src/oscilloscope_gui.py
```

Both scripts use the default audio input. You can test them with the built-in microphone first. An audio input is not a general-purpose oscilloscope probe: never connect mains, unknown voltages, or an unverified generator output directly. External signals require a suitable protected, attenuated interface within the manufacturer's input ratings.

## Source provenance

The original archive contains the report and code screenshots, rather than standalone Python source files. Both scripts were manually transcribed from those screenshots; the original acquisition, plotting, FFT and GUI logic is retained. The [source screenshots](source-screenshots/) are included for comparison. Both transcriptions were syntax-checked, and the GUI FFT function was checked with synthetic tones. The live audio/GUI and original hardware experiments have not been rerun for this repository packaging.

## Authors

Aynaz Rezaeizadeh and Parnia Parhizi — Electrical Engineering, Sharif University of Technology
