<p align="center"><img src="assets/demo.gif" alt="ARA 1190 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1190 logo" width="120"></p>

# ARA 1190 — Compañero de Relaciones Saludables

**Cuida los vínculos que importan, una rutina pequeña a la vez.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1190/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1190 sigue rutinas y cuidados semanales de relaciones saludables: tiempo de calidad, conversaciones de alineación, gratitud, cuidado práctico y conversaciones de reparación. Desde tu lista calcula finalización, minutos planificados por relación, cuidados/reparaciones atrasados (antes del día de referencia y no hechos), la próxima rutina, equilibrio de tiempo entre relaciones y una sugerencia amable.

- Interfaz biblioteca ámbar oscuro con estantería de lomos de relaciones
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código

## Interfaz

![ARA 1190](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

No external dependencies. Python 3.10+, standard library only.

```bash
./bin/ara1190 demo
./bin/ara1190 relationships exemplo/relacoes.json
./bin/ara1190 grafico assets/grafico.svg
./bin/ara1190 serve   # http://127.0.0.1:11900
make check
```

## Demo determinista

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

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1190","porta":11900}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/relationships` | analiza JSON de rutinas de relaciones |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1:11900`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites honestos: organizador privado de las rutinas que defines, no es terapia de pareja/familia, mediación ni atención médica/de salud mental. Si una relación implica violencia, coerción o miedo, busca servicios locales especializados de apoyo o ayuda de emergencia: la seguridad va antes que cualquier rutina.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
