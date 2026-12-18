# ara1910 · Pasta Making Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Proporções, formatos e secagem de massa fresca — na balança, sem chute.**

## O que faz

Calcula ovos, água adicionada, sal, porções, espessura da folha e tempos de cozimento da massa fresca a partir do peso da farinha, formato, hidratação alvo e tempo de secagem planejado, com alertas honestos de segurança alimentar.

## Demo (determinística, offline)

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

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1910 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1910 serve        # http://127.0.0.1:19100
./bin/ara1910 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1910","porta":19100}` |
| `GET /api/demo` | deterministic demo result |
| `POST /api/dough` | main calculation, JSON body like `exemplo/dough.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Orientação de cozinha doméstica: tamanho do ovo e absorção da farinha variam, ajuste pelo tato. Massa fresca com ovo é perecível — refrigere e use em até 2 dias ou congele; secagem longa de massa com ovo em temperatura ambiente não é recomendada. Não substitui autoridade de segurança alimentar.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
