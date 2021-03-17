int led = D7; // Instead of writing D7 over and over again, we'll write led2
// This one is the little blue LED on your board. On the Photon it is next to D7, and on the Core it is next to the USB jack

int motorVoltage = A0;
int analogvalue;

int analogIndex = 0;
int analogValues[10];
int analogAvgValue = 0;

bool ledOn = false;

void setup() {
    Serial.begin(9600);

    Particle.variable("analogAvgValue", analogAvgValue);
    Particle.function("toggleLED", toggleLED);
    
    pinMode(led, OUTPUT);
    digitalWrite(led, LOW);
}

void loop() {
    // Read in the analog value on A0 and store it in an array for later use
    // when calculating average
    analogvalue = analogRead(motorVoltage);
    analogValues[analogIndex] = analogvalue;
    analogIndex++;
    if(analogIndex > 9){
        analogIndex = 0;
    }

    // This prints the value to the USB debugging serial port (for optional debugging purposes)
    Serial.printlnf("%d", analogvalue);
    
    // Calculate the average voltage over the last 1000 milliseconds
    analogAvgValue = (analogValues[0] + analogValues[1] + analogValues[2] + analogValues[3] + analogValues[4] + 
                        analogValues[5] + analogValues[6] + analogValues[7] + analogValues[8] + analogValues[9])/10;
    delay(100);
}

// This is a cloud function that we can call from our Python program
// it should toggle the onboard LED on the Photon
int toggleLED(String s) {
    if(ledOn){
        digitalWrite(led, LOW);
        ledOn = false;
    }
    else {
        digitalWrite(led, HIGH);
        ledOn = true;
    }
    
    return 0;
}
