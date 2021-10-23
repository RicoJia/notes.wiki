/*
  Receive 6 servo angle values from ESP 8266 through wifi at a time, 
  then issue control of 6 Servo Motors
  Author: Rico Ruotong Jia, 2021
*/
#include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

#define SERVO_FREQ 50
#define SERVO_MIN 120
#define SERVO_MAX 480

int MAX_ANGULAR_VEL = 10; // degrees/second

struct Motor{
  // In robotics a common convention is the right-hand rotation, which defines the positive direction of rotation is counter-clockwise of positive z-axis. 
  // Below all angles follow the right-hand convention 
  int min_angle_ = 0;  
  int max_angle_ = 180;   
  // In my setup, all motors have the neutral position at 90
  int neutral_angle_=90;   
  // Therefore we need to "flip" the angle about the neutral position if necessary.
  bool is_claw_ = false;
  bool flip_rotation_ = false;   

  /**
  * @brief: For claw, commanded_angle is the commanded angle between two fingers.
  * @param: commanded_angle: angle commanded by the motion controller
  * @return: angle to be executed on servo after neccesary conversion. 
            -1 if the commanded_angle exceeds angle limits
  */
  double get_real_angle (int commanded_angle){
     if (is_claw_){
         int rotation_angle = commanded_angle/2;
         if (min_angle_ <= rotation_angle && rotation_angle <= max_angle_){
            return max_angle_-rotation_angle - 10;    //offset is 10, due to mislignment of rudder and finger 
         }
         else return -1; 
     }
     else{
       int real_angle = (flip_rotation_) ? 180 - commanded_angle : commanded_angle;
       if (min_angle_ <= real_angle && real_angle <= max_angle_){
         return real_angle; 
       }
       else{
         return -1;
       }
     }
  }
}; 

// Declarations
Motor motors[6]; 
Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver(0x40); 

void set_angle(const double& real_angle, const short& channel_id){
    int pulselength = map(real_angle, 0, 180, SERVO_MIN, SERVO_MAX);
    pwm.setPWM(channel_id, 0, pulselength);
}

void setup(){  
  pwm.begin();
  Serial.begin(9600);
  // Tune oscillator frequency until the output PWM is around 50Hz, 
  // maybe using an oscilloscope
  pwm.setOscillatorFrequency(27000000);
  pwm.setPWMFreq(SERVO_FREQ);  // Analog servos run at ~50 Hz updates
  delay(10); 

  /* Angle Limits: 
      motor 0: [5, 170]
      motor 1: [5, 170] 
      motor 2: [35, 170] 
      motor 3: [10, 140] 
      motor 4: [0, 180] 
      motor 5[0, 130]
    */
  motors[2].flip_rotation_ = true; 
  motors[3].flip_rotation_ = true; 

  motors[5].min_angle_ = 0;
  motors[5].max_angle_ = 90;   // single finger can rotate 90 degrees max. So in total two fingers can be 180 degrees apart
  motors[5].is_claw_ = true;
}

void stop_arm(){
    int degrees[5] = {80, 80, 80, 120, 80};
    for (unsigned int channel_id = 0; channel_id < 4; ++channel_id){
      int pulselength = map(degrees[channel_id], 0, 180, SERVO_MIN, SERVO_MAX);
      pwm.setPWM(channel_id, 0, pulselength);
    }
    Serial.println("RJJE Arm Stopped");
}

void loop(){ 
    int commanded_angles[6] = {90, 90, 90, 90, 90, 90};

    for (unsigned int channel_id = 0; channel_id < 6; ++channel_id){
        double real_angle = motors[channel_id].get_real_angle(commanded_angles[channel_id]);  
        if (real_angle != -1){
            set_angle(real_angle, channel_id); 
        }
        Serial.println("channel_id" + String(channel_id) + "real angle: " + String(real_angle));
    }

    // fresh frequency: 100hz
    delay(10);
}
