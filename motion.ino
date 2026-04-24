int pirPin = 2;

void setup() {
  Serial.begin(9600);
  pinMode(pirPin, INPUT);
}

void loop() {
  int val = digitalRead(pirPin);

  Serial.println(val);   // MUST be println

  delay(500);  // important (not too fast)
}