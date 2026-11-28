import serial
import time
from collections import deque

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


PORTA_SERIAL = "/dev/ttyUSB0"
BAUD_RATE = 9600
QUANTIDADE_PONTOS = 1023
INTERVALO_ATUALIZACAO_MS = 30

# Abre a porta e aguarda o Arduino reiniciar.
arduino = serial.Serial(PORTA_SERIAL, BAUD_RATE, timeout=0.1)
time.sleep(2)
arduino.reset_input_buffer()

dados = deque([0] * QUANTIDADE_PONTOS, maxlen=QUANTIDADE_PONTOS)
texto_recebido = ""

figura, eixo = plt.subplots()
linha, = eixo.plot(range(QUANTIDADE_PONTOS), dados, color="tab:blue", linewidth=2)
eixo.set_ylim(0, 255)
eixo.set_xlim(0, QUANTIDADE_PONTOS - 1)
eixo.set_title("Potenciômetro em tempo real")
eixo.set_xlabel("Amostras")
eixo.set_ylabel("Valor lido")
eixo.grid(True, alpha=0.3)


def atualizar(_frame):
    global texto_recebido

    # Lê todos os bytes disponíveis de uma vez.
    if arduino.in_waiting:
        texto_recebido += arduino.read(arduino.in_waiting).decode(
            "utf-8", errors="ignore"
        )

    # Processa apenas as linhas completas e mantém o conteúdo incompleto no buffer.
    fim_da_linha = texto_recebido.rfind("\n")
    if fim_da_linha == -1:
        linhas_completas = ""
    else:
        linhas_completas = texto_recebido[:fim_da_linha]
        texto_recebido = texto_recebido[fim_da_linha + 1:]

    for texto in linhas_completas.split("\n"):
        texto = texto.strip()
        if not texto:
            continue

        try:
            valor = int(texto)
            if 0 <= valor <= 255:
                dados.append(valor)
        except ValueError:
            # Ignora mensagens inesperadas enviadas pela porta serial.
            continue

    linha.set_ydata(dados)
    return linha,


def main():
    global animacao

    try:
        animacao = FuncAnimation(
            figura,
            atualizar,
            interval=INTERVALO_ATUALIZACAO_MS,
            blit=True,
            cache_frame_data=False,
        )
        plt.show()
    finally:
        arduino.close()


if __name__ == "__main__":
    main()