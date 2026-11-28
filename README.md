# Monitor de Potenciômetro com Arduino

Projeto que lê o valor de um potenciômetro conectado a um Arduino, envia os dados pela porta serial e apresenta a leitura em um gráfico em tempo real usando Python e Matplotlib.

## Demonstração

O gráfico recebe valores entre `0` e `255`, variando conforme a posição do potenciômetro.

## Componentes

- Arduino
- Potenciômetro
- Cabo USB
- Protoboard e jumpers

## Ligação

| Potenciômetro | Arduino |
|---|---|
| Terminal 1 | GND |
| Terminal central | A0 |
| Terminal 2 | 5V |

## Estrutura do projeto

```text
potenciometro/
├── com_serial.py
├── codigo_arduino/
│   └── codigo_arduino.ino
└── README.md
```

## Como executar

### 1. Instale o código no Arduino

1. Abra `codigo_arduino/codigo_arduino.ino` na Arduino IDE.
2. Selecione a placa Arduino correta em **Ferramentas > Placa**.
3. Selecione a porta serial em **Ferramentas > Porta**.
4. Compile e envie o código para a placa.

### 2. Instale o Python e as dependências

É recomendado usar um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pyserial matplotlib
```

### 3. Configure a porta serial

No Linux, o Arduino normalmente aparece em `/dev/ttyUSB0` ou `/dev/ttyACM0`. Confirme com:

```bash
ls /dev/ttyUSB* /dev/ttyACM*
```

Depois, altere esta linha em `com_serial.py`, caso necessário:

```python
PORTA_SERIAL = "/dev/ttyUSB0"
```

Também pode ser necessário liberar a porta serial:

```bash
sudo usermod -a -G dialout "$USER"
```

Saia da sessão e entre novamente após executar o comando acima.

### 4. Execute o monitor

```bash
python com_serial.py
```

Uma janela com o gráfico em tempo real será exibida.

## Funcionamento

1. O Arduino realiza a leitura analógica no pino `A0`.
2. O valor original, que varia entre `0` e `1023`, é convertido para `0` a `255`.
3. O resultado é enviado pela porta serial a `9600 baud`.
4. O programa Python recebe os dados, valida os valores e atualiza o gráfico.

## Tecnologias utilizadas

- Arduino/C++
- Python
- PySerial
- Matplotlib
