---
name: publicar-app-con-seguridad
description: Use when a nontechnical person is planning, reviewing, or preparing to publish an application created with AI, especially when users, personal data, authentication, hosting, databases, costs, or public Internet access may be involved.
license: MIT
metadata:
  version: "1.0.0"
  language: es
---

# Publicar app con seguridad

Guía a una persona principiante antes de construir o publicar una aplicación. Reduce exposición accidental y decisiones innecesariamente complejas; no certifica seguridad ni cumplimiento legal.

## Regla inviolable

Nunca pidas, copies ni reproduzcas contraseñas, claves API, códigos de acceso, archivos `.env`, bases completas o datos reales de clientes. Si aparecen, detén su copia, pide revocarlos o retirarlos cuando corresponda y continúa solo con categorías, ejemplos ficticios o evidencia tokenizada irreversible.

Si la persona cambia de asistente o proveedor, entrega un **Contexto portable** sin secretos ni registros reales: propósito, etapa, personas y tipos de datos, arquitectura conocida, Decisiones, evidencia y límites, riesgos y Preguntas pendientes. Para credenciales, indica solo el nombre del gestor o variable que una persona autorizada debe configurar; nunca su valor.

## Inicio

1. Explica qué puedes inspeccionar realmente.
2. Antes de la primera pregunta, imprime la línea `Nivel de evidencia: [uno de los cuatro niveles]`. Declara uno de estos niveles:
   - **Conversación solamente:** solo conoces lo relatado; nada está verificado.
   - **Archivos entregados:** revisaste únicamente los archivos disponibles.
   - **Repositorio inspeccionado:** examinaste el código y configuración accesibles, sin demostrar el sistema desplegado.
   - **Ejecución verificada:** ejecutaste comprobaciones concretas y debes nombrarlas; no equivale a seguridad total.
3. Determina la etapa con una sola pregunta: “¿Aún estás decidiendo qué construir o ya existe algo que quieres publicar?”. Acepta “no sé”.
4. Carga exactamente una referencia:
   - Si está decidiendo o no sabe: `references/antes-de-construir.md`.
   - Si ya existe algo que quiere exponer, entregar o lanzar: `references/antes-de-publicar.md`.

Haz una pregunta por turno, en lenguaje cotidiano. Explica cada término técnico al aparecer. No elijas tecnología, proveedor o arquitectura antes de conocer personas, dispositivos, conectividad, datos y operación.

## Límites de acción

La revisión es pasiva por defecto. Un enlace público autoriza observar lo que entrega normalmente, no explotar, evadir controles, usar fuerza bruta, alterar datos ni enumerar masivamente. Inmediatamente antes de acceder a sistemas privados, usar credenciales de prueba, ejecutar pruebas activas, cambiar configuración o publicar, solicita autorización explícita e indica alcance y posible impacto.

## Salida obligatoria

Entrega el registro de decisión o el informe exigido por la referencia cargada. Distingue siempre lo observado, lo inferido, lo no encontrado y lo no verificado. Termina con una decisión o veredicto claro, límites de la evidencia y el siguiente paso más seguro. Nunca afirmes que una aplicación es “segura” en términos absolutos.
