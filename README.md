# claude-code-workflow

[![CI](https://github.com/rigobertomeneses/claude-code-workflow/actions/workflows/ci.yml/badge.svg)](https://github.com/rigobertomeneses/claude-code-workflow/actions/workflows/ci.yml)

> Español · [English](#english)

Mi forma de trabajar con **Claude Code** en proyectos reales, empaquetada para reutilizarla: skills que ordenan el
trabajo, agentes que revisan sin tocar el código, un hook que frena acciones riesgosas y reglas que se cargan solo
cuando hacen falta.

La uso a diario en una plataforma SaaS multi-tenant (API en Laravel, panel en React y apps en React Native). Lo que hay
aquí es la versión genérica, sin datos de clientes.

## Qué resuelve

| Problema al trabajar con IA | Pieza que lo resuelve |
|---|---|
| Se mezcla lo pedido, lo propuesto y lo verificado | `plan-senior`: plan en varios archivos, con solicitud congelada, fases, gates y punto de reanudación |
| Supuestos silenciosos | `ask-questions`: todas las decisiones abiertas en una sola tanda, con costo y recomendación |
| «Ya funciona» sin evidencia | Regla de evidencia: comando y salida de esta sesión, o se declara «no ejecutado» |
| Revisiones que cambian código sin avisar | Agentes revisores de **solo lectura** (código, seguridad, rendimiento, contrato de API, documentación, textos) |
| Un `push --force` o un `.env` publicado por error | `hooks/guard.py`: niega lo que nunca corresponde y pregunta antes de lo irreversible |
| Documentación que queda dentro del plan | `document`: siempre dos lados, el plan y la documentación oficial |
| Reglas que nadie lee | `rules/`: se cargan solo al tocar archivos de esa ruta |

Cómo encajan las piezas: [docs/how-it-works.md](docs/how-it-works.md). Por qué así: [docs/philosophy.md](docs/philosophy.md)
y [decisiones](docs/decisions/). Un plan completo de ejemplo: [examples/](examples/README.md).

## Instalación

```bash
git clone https://github.com/rigobertomeneses/claude-code-workflow
cd claude-code-workflow
python scripts/install.py --project ../mi-proyecto          # muestra qué copiaría
python scripts/install.py --project ../mi-proyecto --apply  # copia skills, agentes, reglas, hook y settings
```

Con `--user` instala skills y agentes para todos tus proyectos (`~/.claude`). Nunca pisa un archivo existente sin
`--force`.

## Calidad

- `scripts/validate.py` comprueba el frontmatter de cada skill, agente y regla, y todos los enlaces.
- El hook tiene tests en los dos sentidos: bloquea lo que debe y deja pasar lo demás.
- Ambos corren en GitHub Actions en cada push.

## Qué haría distinto

- Empaquetarlo como plugin de Claude Code con marketplace, para instalarlo con un comando.
- Medir con evaluaciones automáticas si cada skill se activa con los pedidos correctos.

---

## English

My way of working with **Claude Code** on real projects, packaged for reuse: skills that structure the work, agents
that review without touching the code, a hook that stops risky actions, and rules that load only when needed.

I use it daily on a multi-tenant SaaS platform (Laravel API, React admin panel and React Native apps). This is the
generic version, with no customer data.

### What it solves

| Problem when working with AI | Piece |
|---|---|
| Request, proposal and verified result get mixed | `plan-senior`: multi-file plan with a frozen request, phases, gates and a resume point |
| Silent assumptions | `ask-questions`: every open decision in one batch, with cost and a recommendation |
| "It works" without evidence | Evidence rule: a command and its output in this session, or it is reported as not run |
| Reviews that change code silently | **Read-only** reviewer agents (code, security, performance, API contract, docs, copy) |
| An accidental `push --force` or a published `.env` | `hooks/guard.py`: denies what is never reasonable and asks before anything irreversible |
| Documentation trapped inside the plan | `document`: always two sides, the plan and the official docs |
| Rules nobody reads | `rules/`: loaded only when files under that path are touched |

How the pieces fit: [docs/how-it-works.md](docs/how-it-works.md). Why: [docs/philosophy.md](docs/philosophy.md) and the
[decision records](docs/decisions/). A complete example plan: [examples/](examples/README.md).

### Install

```bash
git clone https://github.com/rigobertomeneses/claude-code-workflow
cd claude-code-workflow
python scripts/install.py --project ../my-project          # dry run
python scripts/install.py --project ../my-project --apply  # copies skills, agents, rules, hook and settings
```

`--user` installs skills and agents for all your projects (`~/.claude`). Existing files are never overwritten
without `--force`.

### Quality

`scripts/validate.py` checks the frontmatter of every skill, agent and rule plus every link; the guard has tests for
both directions. Both run on GitHub Actions on every push.

### What I would do differently

Ship it as a Claude Code plugin with a marketplace entry, and add automated evals that check each skill triggers on
the right requests.

## License

[MIT](LICENSE)
