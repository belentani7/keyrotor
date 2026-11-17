# keyrotor — AGENTS.md

> Repositorio del ecosistema belentani7. Adaptado automáticamente con superpowers + impeccable.

## Contexto del proyecto

Repositorio clonado de GitHub (belentani7/keyrotor). Tecnología detectada: python, has-security-md.

## Reglas de desarrollo

### Protocolo spec-first

Toda modificación sigue: PRD → SRS → Design Doc → ADR → Plan → Tests GWT.

### Impeccable (diseño frontend)

Registro brand y product. Pre-ship checklist obligatoria:
- Body text contrast >= 4.5:1
- No muted gray on tinted backgrounds
- Line length capped at 65-75ch
- Display letter-spacing >= -0.04em
- No gradient text
- No side-stripe borders
- No eyebrow on every section
- No identical card grids
- No nested cards
- z-index semántico, nunca 999/9999
- Animaciones con prefers-reduced-motion
- No bounce ni elastic easing
- Touch targets >= 44px
- Estados vacío, error y carga diseñados

### Tokens de diseño (CANON)

- Negro vacío: #05030a
- Rojo neón: #ff073a
- Dorado Zion: #d4af37
- Cyan señal: #4de8e0

## Seguridad

- No commitear secretos, API keys, tokens ni credenciales.
- Ejecutar gitleaks antes de cada push.
- CODEOWNERS: @belentani7 revisión requerida.

## Comandos

- Despliegue: copiar archivos (cero build) salvo que el repo tenga package.json o equivalent.

## Convenciones de commit

`type(scope): summary` (feat, fix, docs, chore, refactor, test, perf, style).


## Pol�tica de contexto (ahorro de tokens)

1. Lee `INDEX.md` primero. NO escanees el repo entero.
2. Localiza con `Select-String` (PowerShell 5.1, sin ripgrep); abre solo el archivo/rango necesario.
3. Presupuesto por turno: retrieval =2 k, mapa =1 k, trabajo =8 k, total =16 k.
4. Revisa con `git diff --stat` y luego `git diff -- <path>`. Nunca archivos completos.
5. No leas lockfiles, node_modules, dist, build, .next, coverage, binarios.
6. /compact al superar 60 % de la ventana; /clear entre tareas distintas.

B�squeda zero-token antes de abrir nada:
```powershell
Select-String -Path src\**\* -Pattern "symbol"        # localiza archivos
Select-String -Path src\**\* -Pattern "symbol" -Context 3   # solo hunks relevantes
git diff --stat                                       # qu� cambi�, sin contenido
git diff -- src/file.py                               # diff dirigido
```
