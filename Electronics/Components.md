## Rectifiers
### Diode Bridge
- [Illustration](https://www.electronics-tutorials.ws/diode/diode_6.html)
- Key points: the waveform is: positive half, negative half. 

## Diodes
### Schottky Diodes
- Basics 
  - See [characterisitc IV curve](https://www.electronics-tutorials.ws/diode/schottky-diode.html)
  - there's a forward and backward region. 

## Regulators
- Motivation: Provide a stable power (voltage) supply,even tho a lithium-ion battery might drop 4.2v - 2.7v, or there's fluctuations.
  - A regulator is ``` Vout = K * V_ref ```
### Low Drop Out regulators (LDO)
- Works same way as linear voltage regulators (see above)

## Small Components
- A comparator outs high when v+>v_, else low

<p align="center">
<img src="./imgs/comparator.png" height="200" width="100"/>
<figcaption align="center">How comparator works</figcaption>
</p>

- Flip-Flop
  - Basic one is active high SR Flip-flop
  - Q is output and Q_ is the opposite; S is set, R is reset. So Q follows S
    - S = 1, R = 0, Q= 1; Q_ = 0; 
    - S = 0, R = 1, Q = 0, Q_ = 1
      - Note that S = 0 does not set Q = 0, it's R that sets Q to 0
      - That's why it's a "latch", s stays on
    - S = 0 R = 0, Q = 0, Q_ = 1
    - S = 1, R = 1, Q = invalid, Q_=invalid
      - they could be both high, both low, you don't know what happens next
      - **So you want to avoid this state**
      - So JK Flip-flop came about
      <p align="center">
      <img src="./imgs/flip_flop.png" height="200" width="200"/>
      <figcaption align="center">flip_flop</figcaption>
      </p>

  - Active low flip-flop, you see S_, R_ for that. When input = 1, you get 0 out
  - The gated ones have an enable

## Micro-Controllers
### STM32
- I2C 
  ```HAL_I2C_IsDeviceReady(&hi2c1, DEVICE_ADDRESS,1, HAL_MAX_DELAY)```
  - all it does is send the address and wait for the ACK from the slave.
  - **It requires the 7 bit address shifted to the left by 1 bit, last bit is R/W**
    - e.g, **0x70 -> 0xE0** 
  - In some datasheet: ```p = stop, s = start```
  - Adding delays: 
    - lower the frequency to ping your sensor may help
    - adding delays b/w multiple sequences will help too. 
  - printf will slow down this process, or may cause hanging
  - last frame / first frame: sending a start bit / stop bit
- Timer 
  - sysclock is for RTOS
  - clocktree in the manual is very important
  - **prescaler = real prescaler - 1, Counter period (value that counts up to) is the same**
  - watch dog: **if someone doesn't kick it, it will try to restart.** 
- Serial
  - use ```\r\n``` (windows style) instead of ```\n```


### 555 Timer
- One-shot timer
  - one shot timer is: when you push a button once, an LED will keep on for a while, then it will stay off again. 
    - E.g, you press a button and you get a stable on waveform for a while. 

    <p align="center">
    <img src="./imgs/one_shot_waveform.png" height="200" width="400"/>
    <figcaption align="center">one_shot_waveform</figcaption>
    </p>
    
    - pinouts of 555 timer: Discharge is key to having this to work

    <p align="center">
    <img src="./imgs/55_timer.png" height="200" width="400"/>
    <figcaption align="center">555 Timer Pinouts</figcaption>
    </p>

    - Internal Circuit of 555
      - Set output pin to high: 

      <p align="center">
      <img src="./imgs/555_set.png" height="400" width="400"/>
      <figcaption align="center">Set 555</figcaption>
      </p>

      - Set output pin to low, because we need to feed high to R thru C2. We want 6 to be Vcc.
        - Note that we assume we have released the button before we want to feed high to R. 

      <p align="center">
      <img src="./imgs/555_reset.png" height="400" width="400"/>
      <figcaption align="center">Reset 555</figcaption>
      </p>

      - So we can put a cap, which takes time to charge and discharge, thus set 555 to high and low

      <p align="center">
      <img src="./imgs/555_cap.png" height="400" width="400"/>
      <figcaption align="center">With capacitor</figcaption>
      </p>
   
      - Finally we can drive an LED

      <p align="center">
      <img src="./imgs/555_full.png" height="400" width="400"/>
      <figcaption align="center">555_full</figcaption>
      </p>

  - Auto-reload timer:  
    - in STM32, there's auto-reload timer, whose value will reset the timer back to 0. (ARR)
      - the timer might be a count-up timer or count-down timer
