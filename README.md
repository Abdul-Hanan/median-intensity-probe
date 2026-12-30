# Median Intensity Probe

A lightweight Python script that loads an image, converts it to grayscale, computes the global median pixel intensity, and reports the percentage of pixels strictly exceeding that median value.

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the script directly from your terminal. It will generate a synthetic test image if none is found, process it, print the computed statistics to stdout, and save a binary result mask as `output_mask.png`.

```bash
python main.py
```