#include <Servo.h>

Servo baseServo;
Servo shoulderServo;
Servo gripperServo;

// Home Position
int baseHome = 90;
int shoulderHome = 90;
int gripperOpen = 20;
int gripperClosed = 70;

void setup()
{
    Serial.begin(9600);

    baseServo.attach(9);
    shoulderServo.attach(10);
    gripperServo.attach(11);

    homePosition();

    Serial.println("Robotic Arm Ready");
}

void loop()
{
    if (Serial.available())
    {
        char command = Serial.read();

        switch (command)
        {
            case 'R':
                pickAndPlaceRed();
                break;

            case 'G':
                pickAndPlaceGreen();
                break;

            case 'B':
                pickAndPlaceBlue();
                break;

            case 'Y':
                pickAndPlaceYellow();
                break;

            case 'H':
                homePosition();
                break;
        }
    }
}

void homePosition()
{
    moveServo(baseServo, baseHome);
    moveServo(shoulderServo, shoulderHome);

    gripperServo.write(gripperOpen);

    delay(500);
}

void pickObject()
{
    moveServo(shoulderServo, 140);

    delay(300);

    gripperServo.write(gripperClosed);

    delay(600);
}

void placeObject(int baseAngle)
{
    moveServo(baseServo, baseAngle);

    delay(300);

    moveServo(shoulderServo, 140);

    delay(300);

    gripperServo.write(gripperOpen);

    delay(500);

    homePosition();
}

void pickAndPlaceRed()
{
    Serial.println("RED");

    pickObject();

    placeObject(30);
}

void pickAndPlaceGreen()
{
    Serial.println("GREEN");

    pickObject();

    placeObject(70);
}

void pickAndPlaceBlue()
{
    Serial.println("BLUE");

    pickObject();

    placeObject(110);
}

void pickAndPlaceYellow()
{
    Serial.println("YELLOW");

    pickObject();

    placeObject(150);
}

void moveServo(Servo &servo, int target)
{
    int current = servo.read();

    if(current < target)
    {
        for(int i=current;i<=target;i++)
        {
            servo.write(i);
            delay(10);
        }
    }
    else
    {
        for(int i=current;i>=target;i--)
        {
            servo.write(i);
            delay(10);
        }
    }
}