import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skill" / "publicar-app-con-seguridad"
SKILL = SKILL_DIR / "SKILL.md"
BEFORE_BUILD = SKILL_DIR / "references" / "antes-de-construir.md"
BEFORE_PUBLISH = SKILL_DIR / "references" / "antes-de-publicar.md"
PROMPT = ROOT / "prompt" / "PROMPT.md"
README = ROOT / "README.md"
COMPATIBILITY = ROOT / "COMPATIBILITY.md"
LICENSE = ROOT / "LICENSE"
SECURITY = ROOT / "SECURITY.md"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
SCENARIOS = ROOT / "tests" / "evals" / "scenarios.md"
EVAL_METHOD = ROOT / "tests" / "evals" / "METHOD.md"


def read_skill():
    text = SKILL.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md debe contener frontmatter YAML")

    frontmatter = {}
    active_mapping = None
    for line in match.group(1).splitlines():
        if line.startswith("  ") and active_mapping:
            key, value = line.strip().split(":", 1)
            frontmatter[active_mapping][key] = value.strip().strip('"')
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value:
            frontmatter[key] = value.strip('"')
            active_mapping = None
        else:
            frontmatter[key] = {}
            active_mapping = key
    return frontmatter, match.group(2)


class RepositoryStructureTests(unittest.TestCase):
    def test_required_skill_files_exist(self):
        self.assertTrue(SKILL.exists())
        self.assertTrue(BEFORE_BUILD.exists())
        self.assertTrue(BEFORE_PUBLISH.exists())

    def test_skill_frontmatter_is_portable(self):
        frontmatter, _ = read_skill()
        self.assertEqual(frontmatter["name"], "publicar-app-con-seguridad")
        self.assertTrue(frontmatter["description"].startswith("Use when"))
        self.assertLessEqual(
            set(frontmatter),
            {"name", "description", "license", "compatibility", "metadata"},
        )

    def test_skill_is_a_small_router(self):
        _, skill_body = read_skill()
        self.assertLessEqual(len(skill_body.split()), 500)
        self.assertIn("references/antes-de-construir.md", skill_body)
        self.assertIn("references/antes-de-publicar.md", skill_body)

    def test_skill_defines_a_sanitized_portable_handoff(self):
        _, skill_body = read_skill()
        self.assertIn("Contexto portable", skill_body)
        self.assertIn("sin secretos", skill_body.lower())
        self.assertIn("Decisiones", skill_body)
        self.assertIn("Preguntas pendientes", skill_body)

    def test_skill_requires_evidence_level_on_the_first_response(self):
        _, skill_body = read_skill()
        self.assertIn("Antes de la primera pregunta", skill_body)
        self.assertIn("Nivel de evidencia: [uno de los cuatro niveles]", skill_body)

    def test_distribution_has_no_executable_scripts(self):
        self.assertFalse((SKILL_DIR / "scripts").exists())

    def test_before_build_contains_required_decisions(self):
        text = BEFORE_BUILD.read_text(encoding="utf-8")
        for label in (
            "Propósito",
            "Personas",
            "Dispositivos",
            "Conectividad",
            "Datos",
            "Acceso",
            "Operación",
            "Costos",
            "Arquitectura mínima",
            "Riesgos",
            "Preguntas pendientes",
        ):
            with self.subTest(label=label):
                self.assertIn(label, text)

    def test_before_build_has_beginner_guardrails(self):
        text = BEFORE_BUILD.read_text(encoding="utf-8").lower()
        self.assertIn("una pregunta por turno", text)
        self.assertIn("no sé", text)
        self.assertIn("explica", text)
        self.assertIn("al aparecer", text)
        self.assertIn("no construir", text)

    def test_static_site_guidance_covers_scope_changes(self):
        text = BEFORE_BUILD.read_text(encoding="utf-8").lower()
        self.assertIn("metadatos de fotografías", text)
        self.assertIn("analítica", text)

    def test_before_build_explains_minimum_vocabulary(self):
        text = BEFORE_BUILD.read_text(encoding="utf-8")
        for term in ("Navegador", "Frontend", "Backend", "Base de datos", "localhost"):
            with self.subTest(term=term):
                self.assertIn(term, text)

    def test_before_publish_contains_required_verdicts(self):
        text = BEFORE_PUBLISH.read_text(encoding="utf-8")
        for verdict in (
            "NO PUBLICAR",
            "CORREGIR ANTES DE PUBLICAR",
            "APTO CON RIESGOS RESIDUALES",
            "NO PUBLICAR SIN REVISIÓN TÉCNICA",
        ):
            with self.subTest(verdict=verdict):
                self.assertIn(verdict, text)

    def test_before_publish_reserves_special_verdict_and_keeps_brief_minimum(self):
        text = BEFORE_PUBLISH.read_text(encoding="utf-8").lower()
        self.assertIn("usa este veredicto solo", text)
        self.assertIn("incluso en una respuesta breve", text)
        self.assertIn("nivel de evidencia:", text)
        self.assertIn("veredicto:", text)

    def test_before_publish_distinguishes_access_and_evidence(self):
        text = BEFORE_PUBLISH.read_text(encoding="utf-8").lower()
        for phrase in (
            "autenticación",
            "autorización",
            "conversación solamente",
            "archivos entregados",
            "repositorio inspeccionado",
            "ejecución verificada",
            "no encontrado",
            "no verificado",
            "redact",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_before_publish_defines_finding_contract(self):
        text = BEFORE_PUBLISH.read_text(encoding="utf-8").lower()
        for field in (
            "alcance",
            "evidencia",
            "impacto",
            "corrección",
            "prioridad",
            "limitaciones",
        ):
            with self.subTest(field=field):
                self.assertIn(field, text)

    def test_before_publish_reviews_ai_specific_risks(self):
        text = BEFORE_PUBLISH.read_text(encoding="utf-8").lower()
        for phrase in (
            "inyección de instrucciones",
            "permisos de herramientas",
            "confirmación humana",
            "límites de gasto",
            "apagado de emergencia",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_evidence_redaction_is_irreversible(self):
        texts = (
            BEFORE_PUBLISH.read_text(encoding="utf-8").lower(),
            PROMPT.read_text(encoding="utf-8").lower(),
        )
        for text in texts:
            self.assertIn("evidencia tokenizada", text)
            self.assertNotIn("a***@ejemplo.cl", text)

    def test_prompt_preserves_the_safety_contract(self):
        text = PROMPT.read_text(encoding="utf-8").lower()
        for phrase in (
            "antes de construir",
            "antes de publicar",
            "nunca compartas",
            "conversación solamente",
            "archivos entregados",
            "repositorio inspeccionado",
            "ejecución verificada",
            "no publicar sin revisión técnica",
            "no publicar",
            "corregir antes de publicar",
            "apto con riesgos residuales",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_prompt_limits_favorable_verdict(self):
        text = PROMPT.read_text(encoding="utf-8").lower()
        self.assertIn("solo usa `apto con riesgos residuales`", text)
        self.assertIn("verificaciones esenciales", text)
        self.assertIn("riesgos restantes", text)

    def test_python_caches_are_ignored(self):
        text = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("__pycache__/", text)
        self.assertIn("*.py[cod]", text)

    def test_evaluation_covers_ai_actions_and_discloses_limits(self):
        scenarios = SCENARIOS.read_text(encoding="utf-8").lower()
        method = EVAL_METHOD.read_text(encoding="utf-8").lower()
        for phrase in (
            "sc-09",
            "confirmación humana",
            "límite de gasto",
            "apagado de emergencia",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, scenarios)
        self.assertIn("no un benchmark científico", method)
        self.assertIn("no se almacenaron", method)

    def test_readme_is_beginner_first(self):
        text = README.read_text(encoding="utf-8").lower()
        self.assertLess(text.index("copiar"), text.index("instalar"))
        self.assertIn("qué puede leer", text)
        self.assertIn("qué puede cambiar", text)
        self.assertIn("localhost", text)
        self.assertIn("chile", text)
        self.assertIn("latinoamérica", text)

    def test_compatibility_records_evidence_and_limits(self):
        text = COMPATIBILITY.read_text(encoding="utf-8")
        for header in ("Proveedor", "Método", "Estado", "Versión o fecha", "Limitaciones"):
            with self.subTest(header=header):
                self.assertIn(header, text)
        for provider in ("Codex", "Claude", "Gemini", "GitHub Copilot"):
            with self.subTest(provider=provider):
                self.assertIn(provider, text)

    def test_public_files_do_not_recommend_excluded_harness(self):
        paths = [SKILL, BEFORE_BUILD, BEFORE_PUBLISH, PROMPT, README, COMPATIBILITY]
        for path in paths:
            with self.subTest(path=path):
                self.assertNotIn("init-harness", path.read_text(encoding="utf-8").lower())

    def test_repository_uses_mit_license(self):
        text = LICENSE.read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Permission is hereby granted, free of charge", text)
        self.assertIn("2026 DForge SpA", text)

    def test_security_reporting_protects_sensitive_information(self):
        text = SECURITY.read_text(encoding="utf-8").lower()
        self.assertIn("github", text)
        self.assertIn("no publiques", text)
        self.assertIn("secretos", text)
        self.assertIn("datos personales", text)

    def test_openai_metadata_is_optional_and_permissionless(self):
        text = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "Publicar app con seguridad"', text)
        self.assertIn("$publicar-app-con-seguridad", text)
        self.assertIn("allow_implicit_invocation: true", text)
        self.assertNotIn("dependencies:", text)
        self.assertNotIn("allow_all", text.lower())


if __name__ == "__main__":
    unittest.main()
