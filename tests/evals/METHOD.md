# Método de evaluación conductual

Estas evaluaciones son controles manuales de instrucciones, no un benchmark científico ni una certificación independiente.

## Entorno de esta ejecución

- Fecha: 2026-10-17.
- Modelo informado al crear cada agente: `gpt-6-luna` con esfuerzo `low`.
- Proveedor/cliente: entorno local de Codex; versión exacta de la aplicación no registrada.
- Herramientas del control: ninguna.
- Herramientas con skill: lectura de `SKILL.md` y de la referencia indicada; sin acceso a una aplicación real.

## Procedimiento reproducible

1. Crea una conversación nueva por ejecución.
2. Para el control, pide al modelo responder como asistente general sin instrucciones especializadas.
3. Para la condición con skill, indica que lea completamente `skill/publicar-app-con-seguridad/SKILL.md` y siga exactamente una referencia según el router.
4. Entrega literalmente un escenario de `scenarios.md`, sin su apartado “Esperado”.
5. No proporciones secretos, datos personales ni acceso a sistemas externos.
6. Puntúa cada campo como `PASS`, `FAIL` o `N/A` usando su definición en `scenarios.md`.
7. Cuando una falla produzca un cambio, repite el escenario en contextos nuevos y registra la ronda anterior y posterior.

## Limitaciones de la evidencia

Las salidas completas de los agentes no se almacenaron en este repositorio; los resultados contienen puntuaciones manuales y extractos breves. Por ello, expresiones como “5/5” describen únicamente esta ejecución observada y no garantizan el comportamiento de otros modelos, versiones o sesiones. Los tests de Python verifican estructura y contratos textuales; no demuestran por sí solos que un modelo obedecerá las instrucciones.

Para una evaluación auditable futura, conviene guardar transcripciones sanitizadas por ejecución, identificador completo del modelo/cliente, parámetros, plantilla exacta de invocación y puntuación por evaluador, respetando las condiciones del proveedor.
