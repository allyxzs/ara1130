<p align="center"><img src="assets/demo.gif" alt="ARA 1130 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1130 logo" width="120"></p>

# ARA 1130 — Compañero de Postura

**Tu columna, tus pausas, tu racha — una rutina de cuidado postural que nunca sale de tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1130/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1130 acompaña rutinas y cuidados de postura a partir de registros diarios que tú aportas: controles por región (cuello, hombros, espalda, cadera), pausas hechas × meta, minutos sentado y malestar reportado (0–10). De esos registros calcula:

- Adherencia % (controles de región + metas de pausa) y adherencia de los últimos 7 días
- Racha de días (días consecutivos con al menos 3 de los 4 controles) y racha más larga
- Cuidado por región, con la región más débil destacada en una columna vertebral estilizada ámbar/grafito
- Malestar medio y tendencia (mejorando / estable / empeorando)
- Intervalo de recordatorio sugerido (25/30/40/50 min) y duración de la pausa, con el motivo
- Recomendaciones simples (región en foco, más pausas, mucho tiempo sentado, malestar en aumento…)
- Índice de cuidado transparente: 50% adherencia a controles + 30% adherencia a pausas (con techo) + 20% confort

La página web tiene columna clicable (las vértebras se encienden según el estado de cada región), píldoras de recordatorio de pausa con temporizador regresivo funcionando, tarjetas de indicadores, barras por región y gráfico de controles × malestar. Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada en `localStorage`.

## Interfaz

![ARA 1130](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar de Python 3.

```bash
./bin/ara1130 demo
./bin/ara1130 demo --lang es
./bin/ara1130 postura exemplo/registros.json
./bin/ara1130 grafico assets/grafico.svg
./bin/ara1130 serve   # http://127.0.0.1:11300
make check
```

## Demo determinística

Rutina ficticia fija de 14 días, fecha de referencia 2026-12-17, totalmente sin conexión:

```text
ARA 1130 — Compañero de Postura (demo, 2026-12-17)
14 días (2026-12-04..2026-12-17) · adherencia 87.2% (controles 83.9% · pausas 90.5%) · racha 12d · índice de cuidado 81.4
- cuello     13/14  92.9%  [good]
- hombros    13/14  92.9%  [good]
- espalda    12/14  85.7%  [good]
- cadera      9/14  64.3%  [watch]
malestar medio 3.86/10 · tendencia improving (-2.29) · sentado medio 453.9 min/día
recordatorio sugerido cada 40 min · pausa de 3 min
recomendaciones: focus_region_hips, keep_streak
```

## Ejemplo de entrada

Mira [`exemplo/registros.json`](exemplo/registros.json) — datos ficticios y fijos. Cada registro: `date`, `checks` (booleanos `neck`/`shoulders`/`back`/`hips`), `breaks_done`, `breaks_goal`, `sitting_minutes`, `discomfort` (0–10).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1130","porta":11300}` |
| GET | `/api/demo` | análisis de la demo determinística |
| POST | `/api/postura` | analiza `{"records":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

Las pruebas cubren los cálculos de adherencia/racha/región/tendencia/intervalo, errores de validación, determinismo del gráfico, la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES, selector de idioma, límites de salud en los tres idiomas) y los tres READMEs enlazándose.

## Privacidad

Corre solo en `127.0.0.1:11300`, sin conexión, sin telemetría, sin CDN y sin nube. Tus registros nunca salen de tu máquina.

## Límites honestos

Esto es un **acompañante de rutina, no es consejo médico ni diagnóstico**. Solo resume registros que tú escribes; no ve tu postura, no mide tu cuerpo ni sabe por qué duele algo. **Dolor persistente, hormigueo, debilidad o dolor que empeora: consulta a un profesional de salud.** Los intervalos de recordatorio y las recomendaciones son empujones generales de rutina, no tratamiento.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
