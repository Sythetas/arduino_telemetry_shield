#include <Arduino.h>
#include <DHT.h>

#define LED_PIN 13
#define LDR_PIN A0
#define DHT_PIN 2
#define DHT_TYPE DHT11

const int DARK_THRESHOLD = 400;
const int BRIGHT_THRESHOLD = 500;

DHT dht(DHT_PIN, DHT_TYPE);

unsigned long lastLightCheck = 0;
unsigned long lastLogTime = 0;
const unsigned long lightInterval = 100;
const unsigned long logInterval = 2000;

int lightRaw = 0;
bool ledState = false;

void setup()
{
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  dht.begin();

  Serial.println("time_ms,ldr,temp_c,humidity,led");
}

void loop()
{
  unsigned long now = millis();

  if (now - lastLightCheck >= lightInterval)
  {
    lastLightCheck = now;
    lightRaw = analogRead(LDR_PIN);

    if (!ledState && lightRaw < DARK_THRESHOLD)
    {
      ledState = true;
      digitalWrite(LED_PIN, HIGH);
    }
    else if (ledState && lightRaw > BRIGHT_THRESHOLD)
    {
      ledState = false;
      digitalWrite(LED_PIN, LOW);
    }
  }

  if (now - lastLogTime >= logInterval)
  {
    lastLogTime = now;

    float humidity = dht.readHumidity();
    float tempC = dht.readTemperature();

    Serial.print(now);
    Serial.print(",");
    Serial.print(lightRaw);
    Serial.print(",");
    if (isnan(tempC))
    {
      Serial.print("ERR");
    }
    else
    {
      Serial.print(tempC, 1);
    }
    Serial.print(",");
    if (isnan(humidity))
    {
      Serial.print("ERR");
    }
    else
    {
      Serial.print(humidity, 1);
    }
    Serial.print(",");
    Serial.println(ledState ? 1 : 0);
  }
}