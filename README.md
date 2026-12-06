# Proyecto IoT: Integración ESP32, ESPHome, Home Assistant y ThingSpeak

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema IoT basado en una tarjeta ESP32 y un sensor ultrasónico HC-SR04, capaz de medir la distancia de objetos y visualizar los datos obtenidos mediante una plataforma de monitoreo en la nube.

El sistema incorpora una pantalla LCD 16x2 con comunicación I2C para mostrar localmente las mediciones.

## 2. Objetivos

- Implementar la adquisición de datos mediante el ESP32 y el sensor HC-SR04.
- Configurar el dispositivo mediante ESPHome.
- Preparar la integración con Home Assistant.
- Transmitir y visualizar mediciones en ThingSpeak.
- Documentar la configuración y las pruebas realizadas.

## 3. Componentes utilizados

| Componente | Función |
|---|---|
| ESP32 DevKit | Unidad de procesamiento y comunicación |
| HC-SR04 | Medición de distancia por ultrasonido |
| LCD 16x2 I2C | Visualización local de mediciones |
| Computador | Procesamiento y transmisión de datos |
| ThingSpeak | Almacenamiento y visualización en la nube |

## 4. Conexiones del hardware

### Sensor ultrasónico HC-SR04

| HC-SR04 | ESP32 |
|---|---|
| TRIG | GPIO 5 |
| ECHO | GPIO 18 |
| VCC | 5 V |
| GND | GND |

**Importante:** El pin ECHO del HC-SR04 trabaja a 5 V. Se utiliza un divisor de tensión para adaptar la señal al nivel de entrada de 3,3 V del ESP32.

### Pantalla LCD 16x2 I2C

| LCD | ESP32 |
|---|---|
| SDA | GPIO 21 |
| SCL | GPIO 22 |
| VCC | Alimentación compatible con el módulo |
| GND | GND |

Dirección I2C configurada: `0x27`.

## 5. Arquitectura del sistema

La arquitectura contempla los siguientes componentes:

1. ESP32: adquisición de las mediciones del sensor.
2. ESPHome: configuración y administración del dispositivo.
3. Home Assistant: integración y automatización de los datos.
4. ThingSpeak: almacenamiento y visualización de las mediciones.

Como alternativa funcional de transmisión, se implementó una conexión USB entre el ESP32 y un computador. Un programa desarrollado en Python procesa las mediciones recibidas por el puerto serial y las envía a ThingSpeak.

## 6. Umbral de proximidad

Se estableció un umbral de 10 cm:

- Valor 1: objeto cercano (distancia menor o igual a 10 cm).
- Valor 0: objeto lejano (distancia superior a 10 cm).

## 7. ThingSpeak

Se configuró un canal con dos campos:

- Field 1: Distancia HC-SR04 (cm).
- Field 2: Estado de proximidad (0/1).

El canal permite consultar gráficamente las mediciones y el estado de proximidad.

## 8. Transmisión de datos

La prueba funcional realizada utiliza:

- Comunicación serial USB a 115200 baudios.
- Puerto serial COM5.
- Programa Python.
- Solicitudes HTTP GET hacia ThingSpeak.
- Intervalo mínimo de 15 segundos entre registros.

La integración alternativa mediante Home Assistant y HTTP POST se encuentra documentada como configuración pendiente de validación.

## 9. Estructura del repositorio

```text
integracion-esp32-homeassistant-thingspeak/
│
├── README.md
│
├── ESPHOME/
│   └── esp32_esphome.yaml
│
├── HOME_ASSISTANT/
│   ├── configuration.yaml
│   ├── automations.yaml
│   ├── scripts.yaml
│   ├── rest_command.yaml
│   └── secrets.yaml.example
│
├── THINGSPEAK/
│   ├── channel_configuration.md
│   └── screenshots/
│
└── EVIDENCIAS/
```

## 10. Seguridad

Las credenciales de Wi-Fi, las claves API y los datos de acceso deben mantenerse fuera del repositorio público. Se utiliza un archivo de ejemplo para documentar las variables requeridas sin publicar información sensible.

## 11. Estado del proyecto

- Adquisición de distancia con ESP32 y HC-SR04: implementada.
- Visualización local mediante LCD: implementada.
- Transmisión USB mediante Python hacia ThingSpeak: probada.
- Visualización de distancia y proximidad en ThingSpeak: probada.
- Integración y automatización mediante Home Assistant: configuración preparada, pendiente de validación integral.