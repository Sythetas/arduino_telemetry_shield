# Arduino Telemetry Shield

My first PCB, sensor, and Arduino project: a custom shield for the Arduino Uno R3 that measures light, temperature, and humidity, turns on an LED when it gets dark, and logs the readings to a computer. 

The board was designed in KiCad, hand soldered, and tested with a multimeter before being powered.

![Assembled shield mounted on an Arduino Uno](hardware/photos/assembled.jpg)

## Sample data

![Light, temperature, and humidity readings](plots/telemetry_20261229_184514.png)

The shaded area shows when the LED was on. Covering the sensor turned it on, and uncovering the sensor turned it off again.

## Hardware

<p>
  <img src="hardware/photos/board-top.jpg" width="48%" alt="Top of the soldered shield">
  <img src="hardware/photos/bare-board.jpg" width="48%" alt="Bare board, silkscreen side">
</p>

*Left: soldered shield from the top. Right: bare board showing the silkscreen side, which faces down once assembled.*

| Part | Ref | Connects to |
|---|---|---|
| Light sensor (LDR) | R1 | Between +5V and A0 |
| 10 kΩ resistor | R2 | Between A0 and GND |
| DHT11 temperature and humidity sensor | J1 | Data on D2 |
| 220 Ω resistor | R3 | Between D13 and the LED |
| 5 mm LED | D1 | Between R3 and GND |

J1 pin order: pin 1 (square pad) is GND, pin 2 is +5V, pin 3 is data. DHT11 modules vary, so check the labels on yours before plugging it in.

The KiCad files are in [`hardware/`](hardware), and the Gerber and drill files are in [`hardware/Outputs/`](hardware/Outputs).

[Schematic (PDF)](hardware/schematic.pdf)

### Assembly notes

- Soldered with lead-free Sn99 Ag0.3 Cu0.7 solder (0.8 mm).
- Before connecting USB, checked that +5V and GND were not shorted, verified the traces, and did a smoke test on a wall charger.
- Electrical tape covers the Uno's metal USB housing to prevent shorts against the underside of the shield.

## How it works

- The light level is checked every 100 ms. The LED turns on below 400 and off above 500. The gap between the two stops it from flickering.
- The DHT11 is read every 2 seconds.
- Timing uses `millis()` instead of `delay()`, so neither task blocks the other.
- Readings are sent over serial at 9600 baud as `time_ms,ldr,temp_c,humidity,led`. A failed sensor reading shows as `ERR`.

## Getting started

You need VS Code with the PlatformIO extension, and Python 3. The logger was used on macOS.

```bash
git clone https://github.com/Sythetas/arduino_telemetry_shield.git
cd arduino_telemetry_shield
```

**Firmware:** open the `firmware` folder in VS Code and click PlatformIO's Upload button.

**Logging and plotting:** close the Serial Monitor, then run these from the top folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r python/requirements.txt
python3 python/logger.py      # press Ctrl+C to stop
python3 python/plot_data.py   # charts the newest log
```

Logs are saved in `data/` and charts in `plots/`.


## What I learned

This project taught me the basics of circuits, PCB design and programming hardware.

- **Circuits:** how breadboards, resistors, LEDs, sensors, voltage and ground work
- **PCB design:** going from a schematic to a board layout in KiCad, then ordering it
- **Assembly:** soldering
- **Software:** C++ to run the sensors on the Arduino, Python to log and plot the data
- **Tools:** VS Code, Git and GitHub

One problem that I ran into was learning how to solder. Previously I had basically no experience with it which meant that I had to learn it all by asking my school's electronics teacher for a short lesson on soldering. At home, I used online tutorials to troubleshoot and figure out effective strategies for soldering dense pin layouts. To combat any soldering mistakes, I also learned how to use a multimeter to check for short circuits.  