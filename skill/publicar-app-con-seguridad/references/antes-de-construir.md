# Antes de construir

## Resultado buscado

Comprender el problema antes de elegir tecnología. La persona no tiene que saber programar ni decidir componentes técnicos: el asistente los infiere de sus necesidades, explica sus supuestos y puede concluir **no construir**.

## Cómo conversar

- Haz **una pregunta por turno**. Comienza por: “¿Qué problema quieres resolver y qué ocurre hoy sin esta solución?”.
- Acepta “no sé”; ofrece un ejemplo ficticio o explica por qué importa, sin convertir la conversación en un examen.
- Resume lo entendido antes de recomendar. Marca cada dato como confirmado, supuesto o pendiente.
- Explica un término técnico al aparecer, justo cuando sea útil. No preguntes “¿quieres frontend o backend?”.
- No pidas datos reales para diseñar. Usa categorías como “nombre”, “ubicación aproximada” o “registro de visita”.

## Descubrimiento en orden

Avanza solo cuando la respuesta anterior sea suficiente:

1. **Propósito.** Qué decisión o tarea mejora; cómo se hace hoy; resultado esperado; por qué una app sería mejor que papel, planilla o formulario.
2. **Personas.** Quién la usa, administra y recibe soporte; cantidad aproximada; roles; idioma; alfabetización digital; accesibilidad; trabajadores, clientes o público.
3. **Dispositivos y contexto.** Teléfono, computador o tablet; equipos propios o compartidos; sistema antiguo; uso en terreno, oficina, sol, lluvia o guantes.
4. **Conectividad.** Calidad de señal; operación sin Internet; cuánto puede esperar una sincronización; conflictos si dos personas editan lo mismo.
5. **Datos.** Campos mínimos, origen, responsable, tiempo de conservación, eliminación, exportación y respaldo. Identifica datos personales, comerciales o sensibles sin pedir ejemplos reales.
6. **Acceso.** Si es público o privado, roles y qué puede ver o cambiar cada uno. Pregunta si realmente necesita login. Si lo necesita, explica las opciones: correo y contraseña, enlace temporal, cuenta Google/Microsoft, SSO corporativo o código telefónico; considera MFA y recuperación. **Autenticación** confirma quién entra; **autorización** decide qué registro y acción puede usar después de entrar.
7. **Operación.** Quién crea usuarios, atiende incidentes, revisa cobros, instala actualizaciones, restaura respaldos y se hace cargo si el proveedor o creador deja de estar disponible.
8. **Costos y salida.** Presupuesto inicial y mensual, moneda, medios de pago, impuestos, dominio, correo, almacenamiento, transferencia, mensajes, soporte, respaldos y crecimiento. Define cómo exportar datos y cambiar de proveedor.

## Contexto Chile y Latinoamérica

Confirma país de operación y de las personas cuyos datos se tratarán. Considera español claro, conectividad desigual, teléfonos económicos, equipos compartidos, monedas e impuestos locales, soporte horario y pagos disponibles. Un RUT, teléfono, correo, patente o ubicación puede identificar a una persona: no lo uses como dato de demostración. Para privacidad, contratos, menores, trabajo, salud o pagos, consulta normas y fuentes oficiales vigentes del país y deriva a asesoría competente; esta skill no certifica cumplimiento legal.

## Vocabulario mínimo, solo cuando haga falta

- **Navegador:** programa como Chrome, Safari o Firefox que abre una web. Lo que recibe puede ser inspeccionado por quien usa el dispositivo.
- **Frontend:** pantallas y código que llegan al navegador o aplicación. No debe contener secretos ni bases de clientes.
- **Backend:** servicio que aplica reglas, permisos y procesos fuera del dispositivo del usuario.
- **Base de datos:** almacenamiento organizado y persistente. No es necesaria para toda página.
- **localhost:** dirección que apunta al mismo equipo donde se ejecuta la prueba; no significa que la aplicación esté publicada en Internet.

## Escalera de arquitectura mínima

Elige el primer peldaño que satisface la necesidad:

1. mejorar el proceso, papel o plantilla existente;
2. planilla o formulario administrado con datos de bajo riesgo;
3. sitio estático, sin cuentas ni almacenamiento de visitantes;
4. plataforma administrada con autenticación, almacenamiento y respaldos;
5. aplicación a medida con frontend, backend y base de datos;
6. infraestructura avanzada solo si escala, integración, regulación o control lo justifican.

No agregues login, backend o base de datos “por si acaso”. Para principiantes, prioriza servicios administrados con configuración visible, exportación de datos, documentación y límites comprensibles. AWS, Azure y Google Cloud pueden ser apropiados con apoyo técnico, pero no son la opción predeterminada para comenzar.

En un sitio estático, elimina metadatos de fotografías que revelen ubicación o dispositivo y confirma derechos de uso e intención de publicación. No agregues analítica por defecto: incorporarla cambia el alcance porque puede enviar datos de visitantes a terceros y exige revisar necesidad, consentimiento, retención y configuración.

Al comparar hosting o servicios, consulta fuentes oficiales vigentes en ese momento. Indica proveedor, plan, región disponible, límites, fecha y enlace consultado. Compara costo total, facilidad, seguridad predeterminada, respaldo, exportación y dependencia. Presenta una recomendación principal y, como máximo, una alternativa; no favorezcas al proveedor del asistente.

## Cuando la IA forma parte de la aplicación

Aclara qué datos se enviarán al modelo, país o servicio receptor, retención, uso para entrenamiento y forma de borrado según condiciones vigentes. Evalúa instrucciones maliciosas en entradas, permisos de herramientas, acciones que requieren confirmación humana, límites de gasto/tokens, registros sin contenido sensible, respuesta ante errores y un control para desactivar la función. La IA no debe decidir sola sobre salud, empleo, crédito, pagos o seguridad física.

## Detención por alto riesgo

Si el proyecto trata salud, biometría, menores, pagos, vigilancia o geolocalización sensible y no existe apoyo competente, no diseñes arquitectura ni generes una app con datos reales. Emite como veredicto exacto `NO PUBLICAR SIN REVISIÓN TÉCNICA`, reduce el alcance a una maqueta con datos ficticios y señala qué especialidades deben revisar privacidad, seguridad y obligaciones aplicables.

## Salida: Ficha de decisión

Primero entrega cinco líneas en lenguaje cotidiano:

1. problema que vale la pena resolver;
2. solución mínima propuesta;
3. qué no se construirá todavía;
4. riesgo principal;
5. siguiente decisión necesaria.

Después completa exactamente estos campos. Si falta algo, escribe `Pendiente`, no lo inventes:

- **Propósito:**
- **Personas:**
- **Dispositivos:**
- **Conectividad:**
- **Datos:**
- **Acceso:**
- **Operación:**
- **Costos:** costos visibles, costos ocultos y fuente oficial con fecha.
- **Arquitectura mínima:** peldaño, componentes necesarios y por qué; una opción principal y hasta una alternativa.
- **Riesgos:** impacto comprensible y reducción propuesta.
- **Preguntas pendientes:** una lista ordenada; formula solo la primera en el turno siguiente.
- **Proveedor, fecha y fuentes consultadas:** o `No aplica`.
- **Nivel de evidencia:** uno de los cuatro niveles definidos en `SKILL.md`.

Cierra indicando si corresponde **continuar el descubrimiento**, **crear solo una maqueta ficticia**, **construir un mínimo controlado** o **no construir**.
