<p align="center"><img src="assets/demo.gif" alt="ARA 1130 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1130 logo" width="120"></p>

# ARA 1130 — Companheiro de Postura

**Sua coluna, suas pausas, sua sequência — uma rotina de cuidados com a postura que nunca sai da sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1130/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1130 acompanha rotinas e cuidados de postura a partir de registros diários que você fornece: checks por região (pescoço, ombros, costas, quadril), pausas feitas × meta, minutos sentado e desconforto relatado (0–10). Desses registros ele calcula:

- Adesão % (checks de região + metas de pausa) e adesão dos últimos 7 dias
- Sequência de dias (dias consecutivos com pelo menos 3 dos 4 checks) e maior sequência
- Cuidado por região, com a região mais fraca destacada numa coluna vertebral estilizada âmbar/grafite
- Desconforto médio e tendência (melhorando / estável / piorando)
- Intervalo de lembrete sugerido (25/30/40/50 min) e duração da pausa, com o motivo
- Recomendações simples (região em foco, mais pausas, muito tempo sentado, desconforto subindo…)
- Índice de cuidado transparente: 50% adesão aos checks + 30% adesão às pausas (com teto) + 20% conforto

A página web tem coluna clicável (vértebras acendem conforme o estado de cada região), pílulas de lembrete de pausa com cronômetro regressivo funcionando, cartões de indicadores, barras por região e gráfico de checks × desconforto. Interface trilíngue EN (padrão) / PT / ES com preferência salva em `localStorage`.

## Interface

![ARA 1130](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão do Python 3.

```bash
./bin/ara1130 demo
./bin/ara1130 demo --lang pt
./bin/ara1130 postura exemplo/registros.json
./bin/ara1130 grafico assets/grafico.svg
./bin/ara1130 serve   # http://127.0.0.1:11300
make check
```

## Demo determinística

Rotina fictícia fixa de 14 dias, data de referência 2026-12-17, totalmente offline:

```text
ARA 1130 — Companheiro de Postura (demo, 2026-12-17)
14 dias (2026-12-04..2026-12-17) · adesão 87.2% (checks 83.9% · pausas 90.5%) · sequência 12d · índice de cuidado 81.4
- pescoço    13/14  92.9%  [good]
- ombros     13/14  92.9%  [good]
- costas     12/14  85.7%  [good]
- quadril     9/14  64.3%  [watch]
desconforto médio 3.86/10 · tendência improving (-2.29) · sentado médio 453.9 min/dia
lembrete sugerido a cada 40 min · pausa de 3 min
recomendações: focus_region_hips, keep_streak
```

## Exemplo de entrada

Veja [`exemplo/registros.json`](exemplo/registros.json) — dados fictícios e fixos. Cada registro: `date`, `checks` (booleanos `neck`/`shoulders`/`back`/`hips`), `breaks_done`, `breaks_goal`, `sitting_minutes`, `discomfort` (0–10).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1130","porta":11300}` |
| GET | `/api/demo` | análise da demo determinística |
| POST | `/api/postura` | analisa `{"records":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

Os testes cobrem as contas de adesão/sequência/região/tendência/intervalo, erros de validação, determinismo do gráfico, a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES, seletor de idioma, limites de saúde nos três idiomas) e os três READMEs se linkando.

## Privacidade

Roda só em `127.0.0.1:11300`, offline, sem telemetria, sem CDN e sem nuvem. Seus registros nunca saem da sua máquina.

## Limites honestos

Isto é um **acompanhante de rotina, não é aconselhamento médico nem diagnóstico**. Ele só resume registros que você digita; não enxerga sua postura, não mede seu corpo nem sabe por que algo dói. **Dor persistente, formigamento, fraqueza ou dor que piora: procure um profissional de saúde.** Intervalos de lembrete e recomendações são empurrões gerais de rotina, não tratamento.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
