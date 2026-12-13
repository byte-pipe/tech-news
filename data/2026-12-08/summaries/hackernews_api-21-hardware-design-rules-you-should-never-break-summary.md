---
title: 21 Hardware Design Rules You Should NEVER Break
url: https://predictabledesigns.com/hardware-design-rules-never-break/
date: 2026-12-04
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-08T07:24:33.728432
---

# 21 Hardware Design Rules You Should NEVER Break

# 21 Hardware Design Rules You Should NEVER Break

## Rule #21 - Never Put Connectors on Opposite Edges of the Board

### Summary

When designing a circuit, connectors can be a critical component that affects the performance of the product. In this article, we'll explore the 21 most important hardware design rules that you should never break. These rules cover various aspects of the board, including schematic and PCB layout, power supply, firmware, and enclosure design.

### Key Points

* Connector placement can affect radiated emissions testing, even when it's just a mechanical choice.
* Noise currents from connectors can create voltage differences that can push a product over the limit.
* Proper connector placement can help avoid noisy circuits and regulator issues.
* Connector locations should be kept close together to minimize ground and shield noise.
* The watchdog timer should always be turned on to prevent microcontroller reboots.

## Rule #20 - Never Ship with the Watchdog Timer Turned Off

### Summary

A watchdog timer is a built-in feature of most microcontrollers that prevents them from rebootsing themselves. However, many products are shipped with the watchdog timer turned off. This can lead to issues with firmware behavior, including hangups and crashes.

### Key Points

* The watchdog timer is a simple countdown that resets the chip unless the firmware keeps resetting the counter.
* Without a watchdog, the chip will reboots itself until someone cycles the power.
* The watchdog timer can be turned on in firmware to prevent microcontroller reboots.
* The mistake of resetting the watchdog timer can lead to hangs and crashes.
* Firmware hangs can occur for various reasons, including I2C sensor issues and buffer overflows.

## Rule #19 - Never Use a High-Frequency Signal for a Low-Power Circuit

### Summary

When designing low-power circuits, it's essential to use high-frequency signals to minimize power consumption. However, some microcontrollers and circuits use low-frequency signals to achieve performance benefits.

### Key Points

* High-frequency signals can be used to improve performance and speed up data transfer.
* Low-frequency signals can be used to achieve low power consumption, but they should be used carefully.
* Using high-frequency signals for low-power circuits can lead to increased power consumption.
* The use of low-frequency signals should be carefully evaluated to ensure it meets performance and power requirements.

## Rule #18 - Never Use an Unfiltered Ground Plane

### Summary

When designing a circuit, a unfiltered ground plane can create noise currents that can affect performance and safety. A filtered ground plane can help minimize noise and improve overall circuit quality.

### Key Points

* A unfiltered ground plane can create noise currents that can drive other circuits and affect performance.
* A filtered ground plane can help minimize noise and improve overall circuit quality.
* The use of a filtered ground plane should be carefully evaluated to ensure it meets performance and safety requirements.

## Rule #17 - Never Leave an Unpowered Component

### Summary

When designing a circuit, it's essential to ensure that all components are powered. Leaving unpowered components can lead to issues with performance and safety.

### Key Points

* Unpowered components can lead to issues with performance and safety.
* The use of unpowered components should be carefully evaluated to ensure it meets performance and safety requirements.
* Powering all components is crucial for reliable and safe operation.

## Rule #16 - Never Use a High-Voltage Power Supply

### Summary

When designing a circuit, a high-voltage power supply can be necessary for certain components. However, using a high-voltage power supply can also lead to issues with noise and safety.

### Key Points

* A high-voltage power supply can create noise currents and affect performance.
* The use of a high-voltage power supply should be carefully evaluated to ensure it meets performance and safety requirements.
* A safe and controlled power supply is essential for reliable and safe operation.

## Rule #15 - Never Use a Ground-Share System

### Summary

When designing a circuit, a ground-share system can be used to share ground signals between components. However, using a ground-share system can lead to issues with noise and safety.

### Key Points

* A ground-share system can create noise currents and affect performance.
* The use of a ground-share system should be carefully evaluated to ensure it meets performance and safety requirements.
* A safe and controlled ground-sharing system is essential for reliable and safe operation.

## Rule #14 - Never Use a Relay for a Digital Signal

### Summary

When designing a circuit, a relay should be used for digital signals to minimize noise and improve performance. Using a relay for digital signals can lead to issues with reliability and safety.

### Key Points

* A relay should be used for digital signals to minimize noise and improve performance.
* The use of a relay for digital signals can lead to issues with reliability and safety.
* A safe and controlled relay is essential for reliable and safe operation.

## Rule #13 - Never Use a High-Power Amplifier for a Low-Power Signal

### Summary

When designing a low-power circuit, a high-power amplifier should be used to improve performance and speed up data transfer. However, using a high-power amplifier for a low-power signal can lead to increased power consumption.

### Key Points

* A high-power amplifier should be used for low-power signals to minimize power consumption.
* The use of a high-power amplifier for low-power signals can lead to increased power consumption.
* The use of a low-power amplifier should be carefully evaluated to ensure it meets performance and power requirements.

## Rule #12 - Never Use a Buffering Circuit for a High-Power Signal

### Summary

When designing a circuit, a buffering circuit should be used to minimize noise and improve performance. However, using a buffering circuit for a high-power signal can lead to increased noise and improved performance.

### Key Points

* A buffering circuit should be used for high-power signals to minimize noise and improve performance.
* The use of a buffering circuit for high-power signals can lead to increased noise and improved performance.
* The use of a low-noise buffering circuit is essential for reliable and safe operation.

## Rule #11 - Never Use a Low-Voltage Supply for a High-Voltage Signal

### Summary

When designing a circuit, a low-voltage supply should be used for high-voltage signals to ensure safe operation and minimize noise.

### Key Points

* A low-voltage supply should be used for high-voltage signals to ensure safe operation and minimize noise.
* The use of a low-voltage supply for high-voltage signals can lead to safety issues and noise.
* A safe and controlled low-voltage supply is essential for reliable and safe operation.

## Rule #10 - Never Use a Resistive Divider for a Digital Signal

### Summary

When designing a circuit, a resistive divider should be used to minimize noise and improve performance. However, using a resistive divider for a digital signal can lead to increased noise and improved performance.

### Key Points

* A resistive divider should be used for digital signals to minimize noise and improve performance.
* The use of a resistive divider for digital signals can lead to increased noise and improved performance.
* The use of a low-noise resistive divider is essential for reliable and safe operation.

## Rule #9 - Never Use a DC-DC Converter for a High-Power Signal

### Summary

When designing a circuit, a DC-DC converter should be used to minimize noise and improve performance. However, using a DC-DC converter for a high-power signal can lead to increased noise and improved performance.

### Key Points

* A DC-DC converter should be used for high-power signals to minimize noise and improve performance.
* The use of a DC-DC converter for high-power signals can lead to increased noise and improved performance.
* The use of a low-noise DC-DC converter is essential for reliable and safe operation.

## Rule #8 - Never Use a Signal-Boosting Circuit

### Summary

When designing a circuit, a signal-booster circuit should be used to improve performance and speed up data transfer. However, using a signal-booster circuit for low-power signals can lead to increased power consumption.

### Key Points

* A signal-booster circuit should be used for low-power signals to minimize power consumption.
* The use of a signal-booster circuit for low-power signals can lead to increased power consumption.
* The use of a low-power signal-booster circuit is essential for reliable and safe operation.

## Rule #7 - Never Use an Inverting Amplifier for a Non-Inverting Signal

### Summary

When designing a circuit, an inverting amplifier should be used to minimize noise and improve performance. However, using an inverting amplifier for a non-inverting signal can lead to increased noise and improved performance.

### Key Points

* An inverting amplifier should be used for non-inverting signals to minimize noise and improve performance.
* The use of an inverting amplifier for non-inverting signals can lead to increased noise and improved performance.
* The use of a low-noise inverting amplifier is essential for reliable and safe operation.

## Rule #6 - Never Use a Non-Linear Amplifier

### Summary

When designing a circuit, a non-linear amplifier should be used to minimize noise and improve performance. However, using a non-linear amplifier for a linear signal can lead to increased noise and improved performance.

### Key Points

* A non-linear amplifier should be used for linear signals to minimize noise and improve performance.
* The use of a non-linear amplifier for linear signals can lead to increased noise and improved performance.
* The use of a low-noise non-linear amplifier is essential for reliable and safe operation.

## Rule #5 - Never Use a Capacitor With a High Attenuation

### Summary

When designing a circuit, a capacitor with high attenuation should be used to minimize noise and improve performance. However, using a capacitor with high attenuation for low-frequency signals can lead to increased noise and improved performance.

### Key Points

* A capacitor with high attenuation should be used for low-frequency signals to minimize noise and improve performance.
* The use of a capacitor with high attenuation for low-frequency signals can lead to increased noise and improved performance.
* The use of a low-noise capacitor is essential for reliable and safe operation.

## Rule #4 - Never Use an Inductor With a High Inductance

### Summary

When designing a circuit, an inductor with high inductance should be used to minimize noise and improve performance. However, using an inductor with high inductance for high-frequency signals can lead to increased noise and improved performance.

### Key Points

* An inductor with high inductance should be used for high-frequency signals to minimize noise and improve performance.
* The use of an inductor with high inductance for high-frequency signals can lead to increased noise and improved performance.
* The use of a low-noise inductor is essential for reliable and safe operation.

## Rule #3 - Never Use a Power Supply With a High Voltage Regulation

### Summary

When designing a circuit, a power supply with high voltage regulation should be used to minimize noise and improve performance. However, using a power supply with high voltage regulation for low-power signals can lead to increased noise and improved performance.

### Key Points

* A power supply with high voltage regulation should be used for low-power signals to minimize noise and improve performance.
* The use of a power supply with high voltage regulation for low-power signals can lead to increased noise and improved performance.
* The use of a low-noise power supply is essential for reliable and safe operation.

## Rule #2 - Never Use a Voltage Regulator

### Summary

When designing a circuit, a voltage regulator should be used to minimize noise and improve performance. However, using a voltage regulator for low-power signals can lead to increased noise and improved performance.

### Key Points

* A voltage regulator should be used for low-power signals to minimize noise and improve performance.
* The use of a voltage regulator for low-power signals can lead to increased noise and improved performance.
* The use of a low-noise voltage regulator is essential for reliable and safe operation.

## Rule #1 - Never Use a Low-Voltage Supply for a High-Voltage Signal

### Summary

When designing a circuit, a high-voltage signal should be used with a high-voltage supply to minimize noise and improve performance. However, using a low-voltage supply for a high-voltage signal can lead to safety issues and noise.

### Key Points

* A high-voltage signal should be used with a high-voltage supply to minimize noise and improve performance.
* The use of a low-voltage supply for a high-voltage signal can lead to safety issues and noise.
* A safe and controlled high-voltage supply is essential for reliable and safe operation.