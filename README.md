# Publicar app con seguridad

Una guía abierta, en español claro, para personas que están creando aplicaciones con IA sin formación técnica. Ayuda a hacer las preguntas correctas antes de elegir tecnología y a revisar evidencia antes de publicar.

Una aplicación puede funcionar perfectamente y aun así exponer información. La facilidad para crear no reemplaza la responsabilidad de comprender qué se está publicando.

Esta guía no programa por ti, no garantiza que una app sea segura y no certifica cumplimiento legal. Su propósito es evitar errores previsibles, reducir el alcance y mostrar cuándo hace falta ayuda especializada.

## Úsala en cinco minutos: copiar el prompt

No necesitas instalar nada:

1. abre [`prompt/PROMPT.md`](prompt/PROMPT.md);
2. copia desde “Inicio del prompt” hasta “Fin del prompt”;
3. pégalo en una conversación nueva con tu asistente;
4. responde una pregunta a la vez; “no sé” es una respuesta válida;
5. no adjuntes secretos ni información real de clientes.

Puedes comenzar diciendo:

> Quiero usar esta guía antes de construir mi aplicación.

o:

> Ya tengo una aplicación y quiero revisarla antes de publicarla.

## Instalar la skill es opcional

Una *skill* es una carpeta de instrucciones reutilizables que un asistente compatible carga cuando reconoce una tarea. El archivo principal está en [`skill/publicar-app-con-seguridad/SKILL.md`](skill/publicar-app-con-seguridad/SKILL.md).

Antes de instalar una skill de Internet, revisa su `SKILL.md`, referencias y cualquier script. La carpeta distribuible `skill/publicar-app-con-seguridad/` no incluye scripts ni dependencias ejecutables; el repositorio sí contiene pruebas de estructura en Python. Descarga el repositorio desde GitHub, inspecciona la carpeta y sigue el método oficial de tu herramienta indicado en [`COMPATIBILITY.md`](COMPATIBILITY.md). Si tu herramienta no admite skills, usa el prompt universal.

También puedes pedir a tu asistente que prepare la instalación, pero dile que primero muestre qué archivos agregará y dónde. No concedas permisos amplios solo para instalar instrucciones.

## Qué puede hacer y qué permisos tiene

La skill por sí sola es texto: no inicia sesión, no abre sistemas y no modifica nada automáticamente.

- **Qué puede leer:** depende de los archivos, enlaces, navegador, repositorio o herramientas que tú entregues y autorices en el producto de IA.
- **Qué puede cambiar:** depende de los permisos de esa herramienta. La guía exige autorización explícita antes de sistemas privados, pruebas activas, cambios de configuración o publicación.
- **Qué no puede probar:** que una aplicación sea segura en términos absolutos o que cumpla todas las leyes.

La skill puede formar parte de las instrucciones o políticas internas de un equipo, pero no reemplaza las políticas superiores del proveedor, la organización, el repositorio ni la ley. Tampoco puede saltarse sus controles.

## Nunca compartas esto

- contraseñas, códigos de acceso o enlaces privados de recuperación;
- claves API, tokens, certificados o archivos `.env`;
- bases completas, respaldos o exportaciones;
- nombres, RUT, teléfonos, correos, ubicaciones o registros reales de clientes;
- información de salud, biometría, pagos o menores.

Describe **tipos de datos** y usa ejemplos ficticios. Si un secreto ya fue publicado, retirarlo de la pantalla no basta: normalmente debe revocarse o rotarse.

## Qué significa el nivel de evidencia

- **Conversación solamente:** el asistente conoce tu relato; nada está verificado.
- **Archivos entregados:** revisó únicamente lo que adjuntaste.
- **Repositorio inspeccionado:** examinó código y configuración disponibles, no necesariamente el sistema publicado.
- **Ejecución verificada:** realizó y nombra comprobaciones concretas; todavía existen límites.

“No encontrado” significa que se buscó dentro de un alcance. “No verificado” significa que faltó acceso o una prueba. Ninguno equivale automáticamente a “no existe”.

## Glosario breve

- **Navegador:** Chrome, Safari, Firefox u otro programa que abre una web. El contenido que recibe puede inspeccionarse.
- **Frontend:** pantallas y código que llegan al navegador o app; no es un lugar secreto.
- **Backend:** servicio que aplica reglas y permisos fuera del dispositivo del usuario.
- **Base de datos:** almacenamiento organizado y persistente; no toda página necesita una.
- **localhost:** tu propio equipo durante una prueba; no significa que algo esté publicado en Internet.

## Diseñada para Chile y Latinoamérica

La guía pregunta país, conectividad, teléfonos compartidos o económicos, idioma, monedas, impuestos, medios de pago y soporte. No congela leyes ni precios en el repositorio: exige consultar fuentes oficiales vigentes. En asuntos de privacidad, menores, salud, trabajo o pagos, deriva a profesionales competentes del país correspondiente.

## Límites y uso responsable

La revisión es pasiva por defecto. Un enlace público no autoriza explotar fallos, evadir accesos, probar fuerza bruta, alterar información ni descargar datos masivamente. Usa sistemas propios o con autorización escrita y minimiza la evidencia personal.

Los veredictos son decisiones operativas según un alcance: `NO PUBLICAR`, `CORREGIR ANTES DE PUBLICAR`, `APTO CON RIESGOS RESIDUALES` o `NO PUBLICAR SIN REVISIÓN TÉCNICA`. El último aplica a salud, biometría, menores, pagos, vigilancia o geolocalización sensible sin apoyo competente.

## Estructura del repositorio

```text
skill/publicar-app-con-seguridad/  Skill portable
prompt/PROMPT.md                    Alternativa para copiar y pegar
COMPATIBILITY.md                    Métodos y estado por proveedor
SECURITY.md                         Reporte responsable de problemas
tests/                              Contratos y evaluaciones conductuales
```

## Contribuir

Se agradecen ejemplos ficticios, mejoras de claridad, pruebas en otros asistentes y correcciones basadas en documentación oficial. No abras issues con secretos, capturas sin redactar ni información personal. Consulta [`SECURITY.md`](SECURITY.md) para reportar vulnerabilidades.

Licencia MIT. Creado para promover experimentación con educación, pensamiento crítico y responsabilidad.

