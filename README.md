# IoT Temperature Monitoring Dashboard

Real-time temperature and humidity monitoring system menggunakan ThingsBoard IoT Platform.

## Deskripsi Project

Project ini adalah sistem monitoring IoT sederhana yang menampilkan data suhu dan kelembaban secara real-time pada dashboard. Data sensor disimulasikan menggunakan script Python yang mengirim data random setiap 5 detik ke ThingsBoard Cloud melalui REST API.

## Fitur

- Monitoring suhu (20-35°C) dan kelembaban (40-80%) secara real-time
- Dashboard interaktif dengan grafik time-series
- Auto-refresh data setiap 5 detik
- Visualisasi data dengan chart dan card widgets

## Tech Stack

- **IoT Platform:** ThingsBoard Cloud
- **Programming Language:** Python 3.x
- **API Protocol:** HTTP REST API
- **Library:** requests

## Cara Kerja

1. Script Python menggenerate data sensor random (temperature & humidity)
2. Data dikirim ke ThingsBoard Cloud via REST API menggunakan access token
3. ThingsBoard menyimpan dan memproses data telemetry
4. Dashboard menampilkan data secara real-time dengan visualisasi chart

## Instalasi & Penggunaan

1. Install dependency:
```bash
pip install -r requirements.txt
```

2. Edit `send_data.py` dan ganti `YOUR_ACCESS_TOKEN_HERE` dengan access token device ThingsBoard kamu

3. Jalankan script:
```bash
python send_data.py
```

4. Buka dashboard di ThingsBoard Cloud untuk melihat data real-time

