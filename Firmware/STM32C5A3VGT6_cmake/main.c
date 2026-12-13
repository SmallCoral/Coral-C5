/**
  ******************************************************************************
  * file           : main.c
  * brief          : Main program body
  *                  Toggle the Core user LED on each debounced USER press.
  ******************************************************************************
  *
  * Copyright (c) 2025 STMicroelectronics.
  * All rights reserved.
  *
  * This software is licensed under terms that can be found in the LICENSE file
  * in the root directory of this software component.
  * If no LICENSE file comes with this software, it is provided AS-IS.
  *
  ******************************************************************************
  */
/* Includes ------------------------------------------------------------------*/
#include "main.h"
#include "stm32c5xx_ll_bus.h"
#include "stm32c5xx_ll_gpio.h"

#define USER_BUTTON_PORT       GPIOD
#define USER_BUTTON_PIN        LL_GPIO_PIN_2
#define USER_LED_PORT          GPIOE
#define USER_LED_PIN           LL_GPIO_PIN_3
#define BUTTON_DEBOUNCE_MS     30U

static void user_gpio_init(void) {
  LL_AHB2_GRP1_EnableClock(LL_AHB2_GRP1_PERIPH_GPIOD | LL_AHB2_GRP1_PERIPH_GPIOE);

  /* D4 is active high. Load the off level before enabling its output. */
  LL_GPIO_ResetOutputPin(USER_LED_PORT, USER_LED_PIN);
  LL_GPIO_SetPinOutputType(USER_LED_PORT, USER_LED_PIN, LL_GPIO_OUTPUT_PUSHPULL);
  LL_GPIO_SetPinSpeed(USER_LED_PORT, USER_LED_PIN, LL_GPIO_SPEED_FREQ_LOW);
  LL_GPIO_SetPinPull(USER_LED_PORT, USER_LED_PIN, LL_GPIO_PULL_NO);
  LL_GPIO_SetPinMode(USER_LED_PORT, USER_LED_PIN, LL_GPIO_MODE_OUTPUT);

  /* SW5 shorts PD2 to GND; R49 provides an external pull-up. */
  LL_GPIO_SetPinPull(USER_BUTTON_PORT, USER_BUTTON_PIN, LL_GPIO_PULL_UP);
  LL_GPIO_SetPinMode(USER_BUTTON_PORT, USER_BUTTON_PIN, LL_GPIO_MODE_INPUT);
}

/**
  * brief:  The application entry point.
  * retval: none but we specify int to comply with C99 standard
  */
int main(void)
{
  /** System Init: this code placed in targets folder initializes your system.
    * It calls the initialization (and sets the initial configuration) of the peripherals.
    * You can use STM32CubeMX to generate and call this code or not in this project.
    * It also contains the HAL initialization and the initial clock configuration.
    */
  if (mx_system_init() != SYSTEM_OK)
  {
    return (-1);
  }
  user_gpio_init();

  /* Start released so a button held during power-up counts as one press. */
  uint32_t stable_pressed = 0U;
  uint32_t sampled_pressed = 0U;
  uint32_t changed_at = HAL_GetTick();

  while (1)
  {
    const uint32_t pressed = (LL_GPIO_IsInputPinSet(USER_BUTTON_PORT, USER_BUTTON_PIN) == 0U);
    const uint32_t now = HAL_GetTick();

    if (pressed != sampled_pressed)
    {
      sampled_pressed = pressed;
      changed_at = now;
    }

    /* Debounce both edges; only a stable press toggles the LED. */
    if ((sampled_pressed != stable_pressed) &&
        ((uint32_t)(now - changed_at) >= BUTTON_DEBOUNCE_MS))
    {
      stable_pressed = sampled_pressed;
      if (stable_pressed != 0U)
      {
        LL_GPIO_TogglePin(USER_LED_PORT, USER_LED_PIN);
      }
    }

    __WFI();
  }
} /* end main */

