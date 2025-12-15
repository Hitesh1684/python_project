#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>

const char* ssid = "Hitesh's S24";
const char* password = "wifi password";

ESP8266WebServer server(80);

#define BLUE_LED D1
#define RED_LED  D2

void handleUnlock() {
  digitalWrite(RED_LED, HIGH);
  digitalWrite(BLUE_LED, LOW);
  delay(10000);
  digitalWrite(RED_LED, LOW);
  digitalWrite(BLUE_LED, HIGH);
  server.send(200, "text/plain", "Door Temporarily Unlocked");
}


void handleLock() {
  digitalWrite(RED_LED, LOW);
  digitalWrite(BLUE_LED, HIGH);
  server.send(200, "text/plain", "Door Locked (Red ON)");
}

void setup() {
  Serial.begin(115200);
  pinMode(RED_LED, OUTPUT);
  pinMode(BLUE_LED, OUTPUT);

  // Start with LOCKED state (Blue ON)
  digitalWrite(RED_LED, LOW);
  digitalWrite(BLUE_LED, HIGH);

  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nConnected!");
  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());

  server.on("/unlock", handleUnlock);
  server.on("/lock", handleLock);
  server.begin();
  Serial.println("Server Started");
}

void loop() {
  server.handleClient();
}
