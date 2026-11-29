# Compatibilidad

La skill usa `SKILL.md` con instrucciones Markdown y referencias, sin scripts ni dependencias. El prompt universal funciona como alternativa conceptual, pero una tabla solo dice `Verificado` cuando esta versión se ejecutó directamente en ese entorno.

Estado revisado el **2026-10-17**. Las capacidades de los productos cambian; confirma siempre su documentación oficial.

| Proveedor | Método | Estado | Versión o fecha | Limitaciones |
|---|---|---|---|---|
| OpenAI Codex | Agent Skill local con `SKILL.md`; alternativa: copiar `prompt/PROMPT.md` | **Prueba manual; versión no fijada** | Codex local, 2026-10-17; modelo `gpt-6-luna`; versión de app no registrada | No se declara compatibilidad verificada por versión. La prueba cubre carga e instrucciones en este entorno, no otros planes, sistemas operativos ni publicación como plugin. |
| Anthropic Claude | Agent Skills en Claude Code; alternativa: copiar el prompt | **No verificado** | Documentación consultada 2026-10-17 | La estructura coincide con la documentación, pero esta versión no fue ejecutada en Claude Code, claude.ai ni API. |
| Google Gemini | Agent Skills en Gemini CLI; alternativa: copiar el prompt | **No verificado** | Documentación de Gemini CLI actualizada 2026-04-30, consultada 2026-10-17 | No fue instalada ni ejecutada; Gemini solicita consentimiento de activación y el comportamiento puede variar por versión. |
| GitHub Copilot | Agent Skills en Copilot CLI; alternativa: copiar el prompt o adaptar instrucciones del repositorio | **No verificado** | Documentación consultada 2026-10-17 | No fue ejecutada; soporte y rutas pueden diferir entre CLI, IDE y agente en la nube. |

## Documentación oficial consultada

- OpenAI: [Skills](https://developers.openai.com/plugins/concepts/skills) y [Build skills](https://developers.openai.com/plugins/build/skills).
- Anthropic: [Mejores prácticas para crear Agent Skills](https://platform.claude.com/docs/es/agents-and-tools/agent-skills/best-practices).
- Google: [Managing Agent Skills in Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/).
- GitHub: [Customizing GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/overview).

## Significado de los métodos

- **Skill local:** el cliente descubre la carpeta y decide cuándo cargar sus instrucciones.
- **Prompt:** la persona copia el texto en una conversación; no hay instalación ni persistencia garantizada.
- **Instrucciones del repositorio:** una adaptación queda ligada a un proyecto concreto y puede cargarse en más conversaciones de ese proyecto.

Antes de instalar desde GitHub, inspecciona todos los archivos. Una skill puede recibir acceso a archivos o herramientas según el cliente; este repositorio no solicita dependencias ni permisos automáticos.
