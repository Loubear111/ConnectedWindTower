int led = D7; // Instead of writing D7 over and over again, we'll write led2
// This one is the little blue LED on your board. On the Photon it is next to D7, and on the Core it is next to the USB jack

double analogValue = 0;
bool ledOn = false;

void setup() {
    // setup cloud variables and functions so we can access them on the
    // central computer's python program
    Particle.variable("analogValue", analogValue);
    Particle.function("toggleLED", toggleLED);
    
    pinMode(led, OUTPUT);
    digitalWrite(led, LOW);
}

void loop() {

}

// function to toggle the onboard LED that we can call from the central computer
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
