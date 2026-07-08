# Scrappy

> An affordable AI-powered self-sorting recycling bin designed to reduce plastic waste using computer vision and automation.

![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-Completed-success)
![Platform](https://img.shields.io/badge/platform-Arduino%20%7C%20Raspberry%20Pi-blue)

---

## About

According to Atmos, **77% of plastic goes to waste every year**. A significant amount of recyclable material is improperly sorted or discarded, making recycling less effective.

Scrappy addresses this problem by providing an affordable, intelligent recycling bin capable of automatically sorting recyclable materials. Unlike many commercial auto-sorting systems that are expensive and inaccessible, Scrappy combines computer vision, microcontrollers, and custom mechanical components to create a low-cost solution that can be built and customized by anyone.

The entire project was completed for **under $75**, making advanced recycling technology more accessible.

---

## Features

- AI-powered object recognition
- Computer vision classification
- Servo-controlled sorting mechanism
- Custom 3D printed mechanical parts
- Built for under **$75**
- Powered by a standard 5V wall adapter
- Easily customizable for different bin sizes
- Modular hardware and software design

---

## How It Works

1. A recyclable item is placed into the bin.
2. The camera captures an image.
3. The trained computer vision model identifies the object.
4. The microcontroller receives the classification result.
5. Servos rotate the sorting mechanism.
6. The item is deposited into the correct compartment.

---

## Hardware

- Arduino Uno
- Raspberry Pi Pico
- Grove Vision AI Camera V2
- Servo Motors
- 16x2 LCD Display
- Custom 3D Printed Components
- 5V Power Supply

---

## Software

The software combines:

- Computer Vision
- Machine Learning Image Classification
- Arduino Control Logic
- Raspberry Pi Pico Communication
- Servo Control

The vision model was trained using hundreds of images of common recyclable objects captured under different:

- Lighting conditions
- Viewing angles
- Orientations

The resulting dataset was validated using a deep learning algorithm to improve classification accuracy.

---

## Project Structure

```text
Scrappy/
│
├── Arduino/
│   └── Arduino control code
│
├── Pico/
│   └── Raspberry Pi Pico communication
│
├── Models/
│   └── Computer vision model
│
├── CAD/
│   └── 3D printed components
│
├── Images/
│   └── Project photos
│
└── README.md
```

---

## Future Improvements

Future versions of Scrappy may include:

- Bluetooth connectivity
- Web dashboard
- Recycling statistics
- Waste tracking
- Mobile app support
- Cloud data synchronization
- Additional recyclable categories

---

## Design Goals

Scrappy was designed to be:

- Affordable
- Lightweight
- Easy to build
- Easy to customize
- Expandable
- Open source

Its modular software and mechanical design allow builders to adapt the system for different recycling bins, use cases, and environments.

---

## Gallery

Add images of:

- Finished bin
- Internal mechanism
- Electronics
- 3D printed parts
- Sorting demonstration

---

## Contributing

Contributions are welcome.

If you have ideas for improving the hardware, software, or computer vision model, feel free to fork the project and submit a pull request.

---

## License

This project is licensed under the MIT License.

---

## Authors

Developed as an affordable engineering solution to improve recycling through automation and artificial intelligence.

---

## Why Scrappy?

Commercial automatic recycling systems often cost hundreds or thousands of dollars.

Scrappy demonstrates that intelligent waste sorting can be built using inexpensive, readily available components while remaining flexible and effective.

By combining AI, embedded systems, and mechanical design into a single low-cost platform, Scrappy helps reduce improperly sorted recyclable waste and encourages more sustainable recycling practices.
