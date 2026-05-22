# Interactive MBTI Flowers

We developed a projection-based interactive installation exploring how we can use movement, colour, and responsive floral behaviours to communicate distinct digital personalities and emotional states. Aiming to promote a kincentric perspective of nature and encourage the audience to treat the world around them with respect. 

---

## Contributers 

Coco Cai and Jocelyn Eddy <br>
2nd Year Creative Computing BSc Students

---

## Installation Guide

This project is based on touch designer. Install it via the link below:

[Touch Designer](https://derivative.ca/community-post/2025-official-update/73153)

Then download the .toe files in the repository and open them in the software.

Additionally the Arduino IDE needs to be installed to run the code for the XIAO-nRF52840. 

[Arduino](https://www.arduino.cc/en/software/)

Once it is installed, go to the library manager and add install the 'LSM6DS3.h' and 'Wire.h' libraries. This step is crucial, otherwise the code will not run. 

To connect the controller, plug the XIAO into your computer using a USB-C cable and run it on arduino but ensure the serial monitor is turned off. 

---

## User Instructions

1. Ensure the controller is firmly held. 
2. Based on the movements written in the next section, perform them to see different visual and emotional responses in the flowers. 

---

## Predicted Outcomes

| Movement              | Emotion  | Hibiscus                      | Hydrangea                                        | Sunflower                                         | Venus Fly Trap                          |
| --------------------- | -------- | ----------------------------- | ------------------------------------------------ | ------------------------------------------------- | --------------------------------------- |
| Arms down             | Sadness  | Loses petals and leaves droop | Petals wither                                    | Petals point downwards and the disk faces upwards | Fly traps close and droop down          |
| Arms outstretched 90° | Calm     | Petals retreat into the stem  | Petals retreat into the stem                     | Petals retreat into the stem                      | Fly traps close                         | 
| Wave slowly           | Joy      | The flower blooms             | Flowers change from purple to pink               | Sunflower opens up and waves it leaf              | The fly traps open up wider             |    
| Shakes                | Anxiety  | Petals fall off one by one    | Colour transitions between purple, pink and blue | Leaves shake back and forth                       | The fly traps open and close constantly |

---


