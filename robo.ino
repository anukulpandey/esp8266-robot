#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>

const char* ssid = "AirFiber-mBWB75";
const char* password = "anukul030601";

ESP8266WebServer server(80);

void handleRoot() {
  Serial.println("📥 Client requested /");
  server.send(200, "text/plain", "Hello World from ESP8266!");
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println();
  Serial.print("Connecting to WiFi: ");
  Serial.println(ssid);

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\n✅ WiFi connected!");
  Serial.print("🤖 ESP8266 IP address: ");
  Serial.println(WiFi.localIP());

  server.on("/", handleRoot);
  server.begin();

  Serial.println("🌐 HTTP server started");
}

void loop() {
  server.handleClient();
}
