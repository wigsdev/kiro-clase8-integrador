---
name: pr-review
description: Use when reviewing pull requests or code diffs before merging. Checks security, correctness against specs, and test coverage.
---
## Checklist de Code Review de Equipo
1. **Corrección:** ¿El código en #Git Diff cumple con los requisitos de .kiro/specs/?
2. **Seguridad:** ¿Valida entradas, previene SQLi/XSS y no expone secretos?
3. **Pruebas:** ¿Existen unit/integration tests para las nuevas funciones?
4. **Estilo:** ¿Respeta Conventional Commits y las convenciones de AGENTS.md?

Formatea el resultado clasificando hallazgos como: Bloqueante, Mejora o Nitpick.
