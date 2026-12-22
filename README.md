# Robot Ester

Proyek praktikum Version Control System (VCS)
dan Continuous Integration (CI) untuk robotika.

## Project Description

Proyek ini mengimplementasikan kontrol PID
sederhana menggunakan Python.

## Project Structure

- src/: Source code PID Controller
- tests/: Unit testing
- docs/: Dokumentasi proyek
- .github/workflows/: CI workflow

## Features

- PID Controller
- Integral Anti-Windup
- Automated Unit Testing
- GitHub Actions CI

## Installation

Pastikan Python 3 sudah terinstal di komputer.

Clone repository:

```bash
git clone https://github.com/Esteraprilyani/robot-ester.git
cd robot-ester

## Usage

Jalankan program PID Controller:

```bash
python src/pid_controller.py
```

Program menampilkan setpoint, kecepatan aktual, error, dan control output.

## Testing

Jalankan unit test:

```bash
python -m unittest discover -s tests -v
```

Pengujian dilakukan untuk memeriksa:
- Proportional control.
- Zero error condition.

## Continuous Integration

Project menggunakan GitHub Actions untuk menjalankan unit test secara otomatis ketika terdapat push ke branch yang ditentukan atau Pull Request menuju branch `main`.