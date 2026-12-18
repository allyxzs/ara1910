# ara1910 · Pasta Making Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Proporciones, formas y secado de pasta fresca — con balanza, sin adivinar.**

## Qué hace

Calcula huevos, agua añadida, sal, porciones, grosor de la lámina y tiempos de cocción de la pasta fresca según peso de harina, forma, hidratación objetivo y tiempo de secado, con avisos honestos de seguridad alimentaria.

## Demo (determinista, sin conexión)

```bash
./bin/ara1910 demo
./bin/ara1910 dough exemplo/dough.json
```

```json
{
  "shape": "fettuccine",
  "flour_g": 400.0,
  "eggs": 4,
  "egg_g": 200,
  "water_ml": 70.0,
  "salt_g": 4.0,
  "total_dough_g": 674.0,
  "portions": 7,
  "thickness_mm": 1.0,
  "cook_fresh_min": 3,
  "cook_dried_min": 7,
  "drying_status": "nest drying ok",
  "warnings": []
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1910 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1910 serve        # http://127.0.0.1:19100
./bin/ara1910 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1910","porta":19100}` |
| `GET /api/demo` | deterministic demo result |
| `POST /api/dough` | main calculation, JSON body like `exemplo/dough.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, validación, determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Guía de cocina casera: el tamaño del huevo y la absorción de la harina varían, ajusta al tacto. La pasta fresca con huevo es perecedera: refrigera y úsala en 2 días o congela; no se recomienda secar mucho tiempo a temperatura ambiente. No sustituye a una autoridad de seguridad alimentaria.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
