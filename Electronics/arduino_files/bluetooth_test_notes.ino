#define LED_OUTPUT 13
#include <SoftwareSerial.h> 

// create a "virual serial port" 
// Bluetooth's Tx -> D10, its Rx -> D11
SoftwareSerial BT(10, 11); 

void setup()
{
  Serial.begin(9600);  //default for HC-06
  pinMode(LED_OUTPUT, HIGH);
}

void loop()
{
  char c; 
  if(BT.available()){
    c= BT.read(); 
    if (c == '1'){
      digitalWrite(LED_OUTPUT, HIGH); 
      delay(100);
    }
  }  

  /* Serial.println(c);  */
  digitalWrite(LED_OUTPUT, LOW); 
  delay(100);
}
