from machine import Pin, UART, ADC
from time import sleep, sleep_ms
import math as m

#Pico B // Receiver

#LED-Pins definiert
rot = Pin(15, Pin.OUT)
grün = Pin(14, Pin.OUT)
gelb = Pin(13, Pin.OUT)

#UART 
uart=UART(0,9600, rx=Pin(17))
uart.init(9600, bits=8, parity=None, stop=1)

#Poti
poti=ADC(Pin(26))

#Zähler für Sekunden ohne Signal
t=0

#Berechnet Zielwert aus der Poti-Auslenkung -> 15°C bis 35°C
def zielwert(pwert):
    z = 20 * pwert / 65535
    ziel = 15.0 + z
    return round(ziel) * 10

#Verarbeitung des empfangenen Temperaturwerts im Vergleich zum Zielwert
def empfangen(wert, ziel):
    print(f"{wert/10} °C")
    if (ziel-10) <= wert <= (ziel+10):
        grün.on()
    elif wert < (ziel-10):
        gelb.on()
    else:
        rot.on()

"""
Vor der Verarbeitung alle LEDs aus
Nach 5 Sekunden ohne neuempfangene Werte fängt die rote LED an zu blinken
Sonstig leuchtet eine der drei LEDs basierend auf dem gesendeten Temperaturwert mittels der empfangen() Methode
Der Wert wird auch geprintet
try / except dient der Überprüfung eines Bugs: Der code ist immer dann abgestürzt, wenn der Wert 250 überschritten hat. Jetzt ist er weg
"""

while True:
    rot.off()
    gelb.off()
    grün.off()
    if uart.any() == 0:
        if t>=5:
            sleep_ms(500)
            rot.toggle()
            grün.off()
            gelb.off()
            sleep_ms(500)
        else:
            t+=1
            sleep_ms(1000)
    else:
        t=0
        daten = uart.readline()
        try:
            empfangen(int(daten), zielwert(poti.read_u16()))
        except (ValueError, TypeError):
            print("kann ich nicht parsen")
        sleep_ms(1000)
    