<p align="center"><img src="assets/demo.gif" alt="ARA 1190 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1190 logo" width="120"></p>

# ARA 1190 — Companheiro de Relações Saudáveis

**Cuide dos vínculos que importam, uma rotina pequena por vez.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1190/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1190 acompanha rotinas e cuidados semanais de relações saudáveis — tempo de qualidade, conversas de alinhamento, gratidão, cuidado prático e conversas de reparo. A partir da sua lista ele calcula conclusão, minutos planejados por relação, itens de cuidado/reparo atrasados (antes do dia de referência e não feitos), a próxima rotina, equilíbrio de tempo entre relações e uma sugestão gentil.

- Interface biblioteca âmbar-escuro com estante de lombadas de relações
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1190](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

No external dependencies. Python 3.10+, standard library only.

```bash
./bin/ara1190 demo
./bin/ara1190 relationships exemplo/relacoes.json
./bin/ara1190 grafico assets/grafico.svg
./bin/ara1190 serve   # http://127.0.0.1:11900
make check
```

## Demo determinística

```text
ARA 1190 — Healthy Relationships Companion (demo, 2026-12-17)
4/9 routines done (44%) · 300 planned minutes/week · spread 80 min
- Partner      1/2 done · 90 min · 1 pending
- Best friend  1/2 done · 70 min · 1 pending
- Sister       1/2 done · 45 min · 1 pending
- Mother       1/2 done · 85 min · 1 pending
- Neighbor     0/1 done · 10 min · 1 pending
overdue repair: Sister — Repair talk after the argument
next up: Neighbor — Thank-you note for the plants (weekday 4 17:00)
suggestion: repair
Note: private organizer, not therapy/mediation; if a relationship involves violence or fear, seek specialized local support.
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1190","porta":11900}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/relationships` | analisa JSON de rotinas de relações |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1:11900`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Limites honestos: organizador privado das rotinas que você define, não é terapia de casal/família, mediação nem cuidado médico/de saúde mental. Se uma relação envolve violência, coerção ou medo, procure serviços locais especializados de apoio ou ajuda de emergência — segurança vem antes de qualquer rotina.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
