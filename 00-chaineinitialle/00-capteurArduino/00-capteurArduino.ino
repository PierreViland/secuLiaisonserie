void setup() {
  Serial.begin(9600);   // Initialisation de la liaison série
}

void loop() {
  char data[4] = {'C', 'I', 'E', 'L'};
  Serial.write(data, 4);   // Envoi des 4 caractères
  delay(4000);             // Pause 1 seconde
}
