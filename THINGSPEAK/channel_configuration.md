# Configuración del canal ThingSpeak

## 1. Información general

- **Nombre del canal:** Proyecto IoT - ESP32
- **Channel ID:** 3610976
- **Tipo de canal:** Privado

## 2. Campos configurados

| Campo | Nombre | Descripción |
|---|---|---|
| Field 1 | Distancia HC-SR04 (cm) | Registra la distancia medida por el sensor ultrasónico |
| Field 2 | Estado de proximidad (0/1) | Indica si un objeto se encuentra dentro del umbral establecido |

## 3. Lógica de proximidad

Se establece un umbral de 10 cm:

- **1:** Objeto cercano, distancia menor o igual a 10 cm.
- **0:** Objeto lejano, distancia superior a 10 cm.

## 4. Visualización

El canal incluye:

- Gráfica de distancia.
- Indicador Gauge para visualizar la distancia.
- Gráfica del estado de proximidad.

## 5. Transmisión de datos

Se realizó una prueba funcional mediante conexión USB entre el ESP32 y el computador. Un programa en Python procesa las mediciones y las transmite a ThingSpeak.

La transmisión se configuró con un intervalo mínimo de 15 segundos entre registros.