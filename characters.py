from machine import Pin, SoftI2C
from pico_i2c_lcd import I2cLcd
from time import sleep

I2C_ADDR = 0x27
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16

i2c = SoftI2C(sda=Pin(4), scl=Pin(5), freq=400000)
lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)

thermometer = bytearray([0x04, 0x0A, 0x0A, 0x0A, 0x0A, 0x1B, 0x1F, 0x0E])
lcd.custom_char(0, thermometer)

umbrella = bytearray([0x00, 0x04, 0x0E, 0x1F, 0x04, 0x04, 0x0A, 0x0C])
lcd.custom_char(1, umbrella)

heart = bytearray([0x00, 0x0A, 0x1F, 0x1F, 0x0E, 0x04, 0x00, 0x00])
lcd.custom_char(2, heart)

try:
    lcd.putstr("Characters")   
    lcd.move_to(0, 1)   # كةرمي بلةى بيشاندانى
    lcd.putchar(chr(0))
    lcd.move_to(2, 1)   # جةتر بيشانداني
    lcd.putchar(chr(1))
    lcd.move_to(4, 1)   # دل پيشاندانى
    lcd.putchar(chr(2))
    
    # چاوەڕوانی بکە تا داخستنی بەرنامەکە
    while True:
        sleep(1)
except KeyboardInterrupt:
    print("Keyboard interrupt")
    lcd.backlight_off()
    lcd.display_off()