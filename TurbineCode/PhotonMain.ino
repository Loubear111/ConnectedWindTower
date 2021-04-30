#define STEP_SIZE_DEGREES 0.1125    // If you are using a different stepper motor, this value most likely will need to change
                                    // based upon the step size listed in the stepper motor device datasheet

int stepper = D0; // pin attached to "STEP" pin on EasyDriver
int direction = D1; // pin attached to "DIR" pin on EasyDriver, HIGH is clockwise, LOW is counter-clockwise

int motorVoltage = A0;
int analogvalue;

int analogIndex = 0;
int analogValues[10];
int analogAvgValue = 0;

bool ledOn = false;

void setup() {
    Serial.begin(9600);

    Particle.variable("analogAvgValue", analogAvgValue);
    Particle.function("rotateStepper", rotateStepper);
    
    pinMode(stepper, OUTPUT);
    digitalWrite(stepper, LOW);
    
    pinMode(direction, OUTPUT);
    digitalWrite(direction, HIGH);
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
// it should rotate the stepper motor a certain amount of degrees
int rotateStepper(String d) {
    int degree = atoi(d);
    
    if(degree < 0){
        digitalWrite(direction, LOW);
        degree = degree * -1;
    }
    else{
       digitalWrite(direction, HIGH); 
    }
    
    int steps = degree / STEP_SIZE_DEGREES;
    
    // One high to low pulse creates one step
    for(int i = 0; i < steps; i++){
        digitalWrite(stepper, HIGH);
        delay(1);
        digitalWrite(stepper, LOW);
        delay(1);
    }
    return 0;
}
