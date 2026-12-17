from machine import ADC, Pin, UART
from time import sleep_ms

uart = UART(0)                         
uart.init(baudrate = 9600, bits=8, parity=None, stop=1, tx=Pin(16), rx=Pin(17))
temperatursensor = ADC(4)

#Formel zur Temperaturberechnung mit Pico aus Datenblatt RP2040 unter BoxDescription_2026, Kapitel 4.9.5
#Spannungsermittlung aus Vorlesung entnommen
def temperatur_messen():
    wert = temperatursensor.read_u16()
    spannung = wert * 3.3 / 65535
    temperatur = 27 - (spannung - 0.706) / 0.001721
    
    return temperatur

#Misst so oft wie 'anzahl' groß ist und berechnet dann den Mittelwert über 1s verteilt
def mittelwert(anzahl):
        summe = 0
        j = 0
        for j in range(anzahl):
            summe += temperatur_messen()
            sleep_ms(1000 // anzahl)
                        
        return summe / anzahl

#sendet den an den Parameter 'wert' übergebenen Wert über uart an Pico B als Textzeile
def transmit(wert):
    uart.write(str(wert) + "\n")

#Anzahl der Messungen pro sekunde, muss IMMER EINE ALS GANZES VIELFACHE 1000 besitzen
    
while True:
    durchschnitt = mittelwert(10)
    transmit(round(durchschnitt * 10))
    #print(durchschnitt)
    
    
    # würde nun 10 Messungen  pro Sekunde machen, Höchstwert = 100 ms, "//", weil es int() braucht um zu funktionieren, normaler Bruch sonst mit float()
    # Übermittlung an Pico B
           
