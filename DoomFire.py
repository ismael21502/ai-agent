from random import randint
import time
#Filas, Columnas
rowsCount = 24
colsCount = 36

fireHeight = 2
fuelLines = 1

framesPerSecond = 30
def turnOff(matrix):
    newMatrix = [[0 if j >= rowsCount-fuelLines else matrix[j][i] for i in range(colsCount)] for j in range(rowsCount)]
    return newMatrix

def turnOn():
    matrix = [[rowsCount if j >= rowsCount-fuelLines else 0 for _ in range(colsCount)] for j in range(rowsCount)]
    return matrix

def get_fire_color(value, max_val=30):
    """Retorna el código de escape ANSI 24-bit para un valor de fuego."""
    if max_val <= 0:
        raise ValueError("max_val debe ser positivo")

    t = max(0.0, min(1.0, value / max_val))

    # Keyframes: (t, R, G, B) — colores más vivos y saturados
    stops = (
        (0.00,  0,   0,   0),  # Rojo oscuro puro
        (0.25, 180,  20,   0),  # Rojo brillante
        (0.50, 255, 100,   0),  # Naranja vivo
        (0.75, 255, 200,  50),  # Amarillo-naranja brillante
        (1.0, 255, 255, 200),  # Blanco-amarillo intenso
    )

    # Buscar el segmento donde cae t
    for i in range(len(stops) - 1):
        if t <= stops[i + 1][0]:
            t0, r0, g0, b0 = stops[i]
            t1, r1, g1, b1 = stops[i + 1]
            p = (t - t0) / (t1 - t0)
            r = round(r0 + p * (r1 - r0))
            g = round(g0 + p * (g1 - g0))
            b = round(b0 + p * (b1 - b0))
            break

    return f"\033[38;2;{r};{g};{b}m"

def printMatrix(matrix):
    for row in matrix:
        for col in range(len(row)):
            currentVal = row[col]
            valToPrint = f"{"00":2}"
            print(f"{get_fire_color(currentVal, rowsCount)}"+valToPrint, end="")
            # if currentVal == rowsCount:
            #     print(f"{valToPrint}", end=' ')
            # elif currentVal > 30:
            #     print(f"\033[1;33m{valToPrint}\033[0m", end=' ') #30 negro, 31 rojo, 33 amarillo
            # elif currentVal > 20:
            #     print(f"\033[38;5;208m{valToPrint}\033[0m", end=' ')                
            # elif currentVal > 10:
            #     print(f"\033[1;31m{valToPrint}\033[0m", end=' ')
            # else:
            #     print(f"\033[1;30m{valToPrint}\033[0m", end=' ')
        print()

def generateNewMatrix(oldMatrix):
    newMatrix = [row[:] for row in oldMatrix] 
    for i in range(colsCount):
        for j in range(rowsCount-fuelLines):
            
            # if j >= rowsCount:
            #     break
            colIndex = i-randint(0,fireHeight)
            if colIndex < 0:
                # continue
                colIndex+=colsCount
            newMatrix[j][colIndex] = max(newMatrix[j+1][i] - randint(0,fireHeight),0)
    return newMatrix

count = 0
matrix = turnOn()
isOn = True
interval = 100
while True:
    printMatrix(matrix)
    matrix = generateNewMatrix(matrix)
    print()
    count += 1
    if count%interval == 0:
        if not isOn:
            matrix = turnOn()
            isOn = True
            interval = 100
        else: 
            matrix = turnOff(matrix)
            isOn = False
            interval = 50
    time.sleep(1/framesPerSecond)