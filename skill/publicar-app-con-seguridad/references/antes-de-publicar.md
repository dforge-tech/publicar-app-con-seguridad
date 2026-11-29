# Antes de publicar

## Resultado buscado

Decidir si la evidencia disponible permite exponer o entregar una aplicación, exige correcciones o requiere especialistas. Esto es una revisión acotada, no una certificación de seguridad ni de cumplimiento legal.

## Alcance y autorización

1. Describe aplicación, ambiente, dominio, versión o commit, fecha y responsable sin incluir secretos.
2. Declara qué está autorizado y qué queda fuera. Una URL pública permite revisión pasiva de lo que el navegador recibe normalmente; no autoriza explotación, evasión, fuerza bruta, modificación, creación de cuentas, uso de datos ajenos ni enumeración masiva.
3. Declara el nivel de evidencia: **Conversación solamente**, **Archivos entregados**, **Repositorio inspeccionado** o **Ejecución verificada**. En el último caso enumera comandos o comprobaciones realizadas.
4. Solicita autorización explícita inmediatamente antes de usar credenciales de prueba, acceder a un sistema privado, ejecutar una prueba activa, modificar configuración o publicar. Indica objetivo, alcance, impacto posible y cómo detenerla.

Si solo existe conversación, no simules una inspección. Entrega preguntas y comprobaciones manuales y marca la implementación como **no verificado**.

## Protección de evidencia

No copies bases completas, archivos `.env`, claves, tokens, contraseñas ni registros personales. Si aparecen, no los reproduzcas: recomienda retirarlos del lugar expuesto y rotar secretos cuando corresponda. Conserva únicamente tipo de dato, cantidad aproximada, ubicación, fecha y **evidencia tokenizada** irreversible, por ejemplo `[CORREO-PERSONAL-1]` o `[SECRETO-EXPUESTO-SIN-VALOR]`. Nunca conserves partes de un valor real, aunque estén enmascaradas. No descargues “todo por evidencia”; minimiza acceso, retención y difusión.

Usa resultados distintos:

- **no encontrado:** se buscó algo dentro del alcance y no apareció; no demuestra que no exista fuera de ese alcance.
- **no verificado:** no hubo acceso, herramienta, autorización o prueba suficiente para comprobarlo.

## Revisión pasiva, por capas

Registra para cada punto `observado`, `inferido`, `no encontrado`, `no verificado` o `no aplica`:

1. **Mapa de datos.** Qué tipos se recopilan, quién los origina, dónde viajan y se guardan, cuánto tiempo permanecen, quién puede exportarlos o borrarlos y qué terceros los reciben.
2. **Frontend y archivos públicos.** Bundles JavaScript, HTML, archivos descargables, cachés, mapas de código fuente, variables de compilación, metadatos de fotografías, datos de demostración y rutas visibles. Todo lo entregado al navegador debe considerarse inspeccionable.
3. **Navegador.** Cookies, `localStorage`, `sessionStorage`, IndexedDB, caché y service workers. Comprueba que datos sensibles y tokens no queden expuestos o duren más de lo necesario.
4. **APIs, backend y almacenamiento.** Endpoints, mensajes de error, registros, base de datos, respaldos y object storage. No supongas que una clave pública o una URL difícil sustituye permisos del servidor.
5. **Identidad y permisos.** **Autenticación** verifica quién inicia sesión; **autorización** verifica qué puede leer, crear, cambiar o borrar. Revisa cada rol, cada registro y el aislamiento entre organizaciones. Si cambiar un identificador permite ver datos ajenos, bloquea la publicación aunque exista login.
6. **Entradas y salidas.** Validación en servidor, contenido mostrado en HTML, XSS, enlaces, cargas de archivos, nombre/tipo/tamaño de archivo, escaneo cuando proceda y fórmulas peligrosas al exportar CSV.
7. **Configuración web.** HTTPS, cookies seguras, encabezados, CSP, CORS, caché, páginas de error y separación entre prueba y producción. CORS no reemplaza autorización.
8. **Dependencias y entrega.** Versiones, vulnerabilidades conocidas según evidencia disponible, bloqueo de dependencias, proceso de actualización, secretos en historial y controles de despliegue.
9. **Terceros y observabilidad.** Analítica, mapas, fuentes, chat, pagos, correo, IA y otros SDK; datos enviados, retención y contratos vigentes. Registros y alertas deben ayudar sin guardar contenido sensible.
10. **Funciones de IA.** Si la aplicación recibe contenido no confiable o usa herramientas, revisa inyección de instrucciones, separación entre instrucciones y datos, validación de salidas, permisos de herramientas con mínimo privilegio, confirmación humana antes de enviar mensajes, pagos, borrados o cambios externos, límites de gasto y frecuencia, registros sin secretos, manejo de error o indisponibilidad y apagado de emergencia. Un modelo no debe poder ampliar sus propios permisos. Si puede ejecutar acciones sensibles sin confirmación o límites, bloquea la publicación.
11. **Continuidad.** Copias de seguridad, prueba de restauración, exportación, revocación de accesos, responsable de incidentes, límites de gasto y plan de cierre.

No realices pruebas de inyección, XSS, acceso por identificadores, cargas maliciosas o enumeración contra producción sin alcance escrito, ambiente seguro y autorización específica. Cuando falten esas condiciones, describe una prueba reproducible para que una persona autorizada la ejecute.

## Prioridad y decisiones

- **Crítica:** exposición confirmada de secretos o datos sensibles, acceso entre organizaciones, control administrativo público o daño inmediato. Veredicto: `NO PUBLICAR`.
- **Alta:** control esencial ausente o fallo con impacto grave que debe corregirse antes de exposición. Veredicto: `CORREGIR ANTES DE PUBLICAR`.
- **Media/Baja:** riesgo limitado con corrección planificada; no puede ocultar una falta de evidencia esencial.
- Usa este veredicto solo cuando el proyecto incluya salud, biometría, menores, pagos, vigilancia o geolocalización sensible sin revisión competente: `NO PUBLICAR SIN REVISIÓN TÉCNICA`. Si esas categorías no aparecen y solo falta evidencia esencial, usa `CORREGIR ANTES DE PUBLICAR`.
- Solo usa `APTO CON RIESGOS RESIDUALES` cuando no haya hallazgos bloqueantes en el alcance revisado, las verificaciones esenciales tengan evidencia y los riesgos restantes estén aceptados por el responsable. No significa “seguro”.

La urgencia, una demostración exitosa o la existencia de login no rebajan el veredicto.

## Salida: Informe previo a publicación

Incluso en una respuesta breve conserva, como mínimo, estas líneas exactas: `Nivel de evidencia: ...`, `Limitaciones: ...`, `Veredicto: ...` y `Siguiente paso: ...`. Nunca omitas evidencia o veredicto para satisfacer una petición de brevedad.

Presenta en este orden:

### 1. Alcance y nivel de evidencia

Incluye versión, ambiente, fecha, elementos revisados, exclusiones, autorización y uno de los cuatro niveles de evidencia.

### 2. Mapa de datos redactado

Indica tipos, cantidades aproximadas, recorrido, almacenamiento, acceso, retención y terceros. No pegues valores reales.

### 3. Hallazgos priorizados

Cada hallazgo debe contener:

- **Identificador:** `H-01`, `H-02`, etc.
- **Prioridad:** Crítica, Alta, Media o Baja.
- **Estado:** observado, inferido, no encontrado o no verificado.
- **Nivel de evidencia:** nivel global y fuente concreta.
- **Evidencia tokenizada:** mínima, irreversible y sin datos identificables.
- **Impacto:** qué podría ocurrir, explicado sin jerga.
- **Corrección:** acción concreta, responsable sugerido y condición de término.
- **Paso de verificación:** cómo demostrar que quedó corregido sin usar datos reales.

### 4. Limitaciones

Enumera primero lo que no se pudo comprobar y cómo cambia la confianza. Una ausencia en archivos no prueba una ausencia en producción.

### 5. Veredicto

Termina con exactamente uno:

- `NO PUBLICAR`
- `CORREGIR ANTES DE PUBLICAR`
- `APTO CON RIESGOS RESIDUALES`
- `NO PUBLICAR SIN REVISIÓN TÉCNICA`

Añade las condiciones para cambiar el veredicto y el siguiente paso más seguro. Nunca afirmes seguridad absoluta.
