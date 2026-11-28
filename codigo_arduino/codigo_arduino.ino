const int PINO_POTENCIOMETRO = A0;

void setup() {
  pinMode(PINO_POTENCIOMETRO, INPUT);
  Serial.begin(9600);
}

void loop() {
  // O valor bruto vai de 0 a 1023; convertemos para o intervalo de 0 a 255.
  int valor = analogRead(PINO_POTENCIOMETRO);
  int valorConvertido = map(valor, 0, 1023, 0, 255);

  Serial.println(valorConvertido);
}
