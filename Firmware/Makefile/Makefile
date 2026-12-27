# GNU Makefile for AVR-LAB16 HEXACORE (ATmega16A-PU @ 16.000 MHz)
# Usage (from Firmware/ directory):
#   make -f Makefile/Makefile all
#   make -f Makefile/Makefile clean
#   make -f Makefile/Makefile flash APP=13_hexacore_demo PORT=/dev/ttyUSB0 PROG=usbasp

MCU      := atmega16
F_CPU    := 16000000UL
CC       := avr-gcc
OBJCOPY  := avr-objcopy
OBJDUMP  := avr-objdump
SIZE     := avr-size
AVRDUDE  := avrdude

ROOT     := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
INCDIR   := $(ROOT)/include
DRVDIR   := $(ROOT)/drivers
APPDIR   := $(ROOT)/applications
BUILDDIR := $(ROOT)/build

CFLAGS   := -mmcu=$(MCU) -DF_CPU=$(F_CPU) -Os -std=gnu11 \
            -Wall -Wextra -Wshadow -ffunction-sections -fdata-sections \
            -I$(INCDIR)
LDFLAGS  := -mmcu=$(MCU) -Wl,--gc-sections

DRV_SRCS := $(wildcard $(DRVDIR)/*.c)
DRV_OBJS := $(patsubst $(DRVDIR)/%.c,$(BUILDDIR)/drv_%.o,$(DRV_SRCS))

APPS := 01_gpio_test \
        02_led_blink \
        03_button_led \
        04_timer_interrupt \
        05_pwm_servo \
        06_adc_monitor \
        07_uart_echo \
        08_spi_loopback \
        09_i2c_eeprom \
        10_lcd_display \
        11_external_interrupts \
        12_buzzer_melody \
        13_hexacore_demo

PROG ?= usbasp
APP  ?= 13_hexacore_demo

.PHONY: all clean sizes flash

all: $(BUILDDIR) $(foreach a,$(APPS),$(BUILDDIR)/$(a).hex) sizes

$(BUILDDIR):
	mkdir -p $(BUILDDIR)

$(BUILDDIR)/drv_%.o: $(DRVDIR)/%.c | $(BUILDDIR)
	$(CC) $(CFLAGS) -c $< -o $@

define APP_RULE
$(BUILDDIR)/$(1).elf: $(APPDIR)/$(1)/main.c $(DRV_OBJS) | $(BUILDDIR)
	$(CC) $(CFLAGS) $$< $(DRV_OBJS) $(LDFLAGS) -Wl,-Map,$(BUILDDIR)/$(1).map -o $$@

$(BUILDDIR)/$(1).hex: $(BUILDDIR)/$(1).elf
	$(OBJCOPY) -O ihex -R .eeprom $$< $$@
endef

$(foreach a,$(APPS),$(eval $(call APP_RULE,$(a))))

sizes: $(foreach a,$(APPS),$(BUILDDIR)/$(a).elf)
	@echo "=== ATmega16A Memory Report (Flash limit: 16384 B, SRAM limit: 1024 B) ==="
	@for a in $(APPS); do \
		printf "%-24s " "$$a:"; \
		$(SIZE) -C --mcu=$(MCU) $(BUILDDIR)/$$a.elf | grep -E "Program:|Data:" | tr '\n' ' '; \
		echo ""; \
	done

flash: $(BUILDDIR)/$(APP).hex
	$(AVRDUDE) -p m16 -c $(PROG) -U flash:w:$(BUILDDIR)/$(APP).hex:i

clean:
	rm -rf $(BUILDDIR)/*.o $(BUILDDIR)/*.elf $(BUILDDIR)/*.hex $(BUILDDIR)/*.map
