#include "LSM6DS3.h"
#include "Wire.h"

LSM6DS3 myIMU(I2C_MODE, 0x6A);

void setup() {

    Serial.begin(9600);

    while (!Serial);

    if (myIMU.begin() != 0) {
        Serial.println("Device error");
    }
}

void loop() {

    float ax = myIMU.readFloatAccelX();
    float ay = myIMU.readFloatAccelY();
    float az = myIMU.readFloatAccelZ();

    float gx = myIMU.readFloatGyroX();
    float gy = myIMU.readFloatGyroY();
    float gz = myIMU.readFloatGyroZ();

    Serial.print(ax);
    Serial.print(",");

    Serial.print(ay);
    Serial.print(",");

    Serial.print(az);
    Serial.print(",");

    Serial.print(gx);
    Serial.print(",");

    Serial.print(gy);
    Serial.print(",");

    Serial.println(gz);

    delay(1000);
}