# REPO CARD

## Tree (depth 3)
```
    always.mdc
    bug_report.md
    bug_report.yml
    config.yml
    feature_request.md
  PULL_REQUEST_TEMPLATE.md
  dependabot.yml
    ci.yml
    codeql.yml
    deploy-pages.yml
    hygiene.yml
    security.yml
404.html
AGENTS.md
BIBLIA.md
CHANGELOG.md
CODEOWNERS
CODE_OF_CONDUCT.md
CONTRIBUTING.md
LICENSE
README.md
SECURITY.md
SECURITY_AUDIT_PROTOCOL.md
  belentani-ui.css
  belentani-ui.js
accesibilidad.html
ampliacion.html
    ux-enhance.css
    ux-kit.js
    ux-tokens.css
  FICHA.md
  NARRATIVA.md
  PALETA.md
  catalogo.json
  catalogo.py
  DEPLOYED.md
docs.html
  BIBLIA.md
  CODE_OF_CONDUCT.md
  CONTRIBUTING.md
  LICENSE
  README.md
    FICHA.md
    NARRATIVA.md
    PALETA.md
    catalogo.json
    catalogo.py
  index.html
    COBRO.md
    DEMO.md
    METRICAS.md
    OFERTA.md
    ONEPAGER.md
    PAYWALL.md
    precios.json
    test_basic.py
hero.css
hero.js
index.html
  PKG-INFO
  SOURCES.txt
  dependency_links.txt
  entry_points.txt
  requires.txt
  top_level.txt
  BIBLIA.md
  CODE_OF_CONDUCT.md
  CONTRIBUTING.md
  LICENSE
  README.md
  __init__.py
  __main__.py
    FICHA.md
    NARRATIVA.md
    PALETA.md
  breaker.py
  cache.py
    catalogo.json
    catalogo.py
    COBRO.md
    DEMO.md
    METRICAS.md
    OFERTA.md
    ONEPAGER.md
    PAYWALL.md
    precios.json
  providers.py
  redact.py
  router.py
  secrets.py
  server.py
netlify.toml
  BIBLIA.md
  CODE_OF_CONDUCT.md
  CONTRIBUTING.md
  LICENSE
  README.md
    FICHA.md
    NARRATIVA.md
    PALETA.md
    catalogo.json
    catalogo.py
  llm-models.csv
  llm-models.json
    COBRO.md
    DEMO.md
    METRICAS.md
    OFERTA.md
    ONEPAGER.md
    PAYWALL.md
    precios.json
    test_basic.py
  COBRO.md
  DEMO.md
  ENLACE-README.md
  FICHA.md
  METRICAS.md
  OFERTA.md
  ONEPAGER.md
  PAYWALL.md
    ajuste-001.md
    ajuste-002.md
    ajuste-003.md
    ajuste-004.md
    ajuste-005.md
    ajuste-006.md
    ajuste-007.md
    ajuste-008.md
    ajuste-009.md
    ajuste-010.md
    ajuste-011.md
    ajuste-012.md
    ajuste-013.md
    ajuste-014.md
    ajuste-015.md
    ajuste-016.md
    ajuste-017.md
    ajuste-018.md
    ajuste-019.md
    ajuste-020.md
    ajuste-021.md
    ajuste-022.md
    ajuste-023.md
    ajuste-024.md
    ajuste-025.md
    ajuste-026.md
    ajuste-027.md
    ajuste-028.md
    ajuste-029.md
    ajuste-030.md
    ajuste-031.md
    ajuste-032.md
    ajuste-033.md
    ajuste-034.md
    ajuste-035.md
    ajuste-036.md
    ajuste-037.md
    ajuste-038.md
    ajuste-039.md
    ajuste-040.md
    ajuste-041.md
    ajuste-042.md
    ajuste-043.md
    ajuste-044.md
    ajuste-045.md
    ajuste-046.md
    ajuste-047.md
    ajuste-048.md
    ajuste-049.md
    ajuste-050.md
  precios.json
privacidad.html
pyproject.toml
  README.md
  fetch_open_data.py
  find_deploys.py
  secret_scan.py
  BIBLIA.md
  CODE_OF_CONDUCT.md
  CONTRIBUTING.md
  LICENSE
  README.md
    FICHA.md
    NARRATIVA.md
    PALETA.md
    catalogo.json
    catalogo.py
  index.html
    COBRO.md
    DEMO.md
    METRICAS.md
    OFERTA.md
    ONEPAGER.md
    PAYWALL.md
    precios.json
    test_basic.py
  test_breaker.py
  test_cache.py
  test_redact.py
  test_router.py
```

## Signatures
### data/catalogo.py
def info
### frontend/tests/test_basic.py
def test_repo_exists
### keyrotor/__main__.py
def _env_float_opt
def _env_int_opt
def build_router
def cmd_serve
def cmd_chat
def cmd_status
def build_parser
def main
### keyrotor/breaker.py
class State
class CircuitBreaker
### keyrotor/cache.py
class TTLCache
### keyrotor/providers.py
class Provider
def _gemini_payload
def _chat_url
def _env_model
def resolve_url
### keyrotor/redact.py
def _redact_repl
def redact
def find_secrets
def mask_key
class Redactor
### keyrotor/router.py
class FakeResponse
def _requests_transport
class RouterResult
class _ProviderStats
class RotatingRouter
### keyrotor/secrets.py
def load_keys
def provider_order_from_env
### keyrotor/server.py
def _find_index_html
def _make_handler
class RotorServer
def build_app
def run
### open-data/tests/test_basic.py
def test_repo_exists
### scripts/fetch_open_data.py
def _per_mtok
def _iso
def fetch
def normalize
def write
def main
### scripts/secret_scan.py
def should_scan
def scan
def main
### site/tests/test_basic.py
def test_repo_exists
### tests/test_breaker.py
def test_starts_closed
def test_threshold_failures_opens
def test_allow_false_when_open
def test_cooldown_passes_to_half_open
def test_success_closes_after_half_open
def test_half_open_failure_reopens
def test_success_resets_failure_counter
### tests/test_cache.py
def make_cache
def test_set_get_hit
def test_get_missing_is_miss
def test_ttl_expiry
def test_ttl_not_yet_expired
def test_hit_rate_math
def test_hit_rate_zero_when_empty
def test_clear
### tests/test_redact.py
def test_redact_openai_style_key
def test_redact_nvidia_key
def test_redact_openrouter_key
def test_redact_google_oauth_token
def test_redact_jwt
def test_redact_github_pat
def test_find_secrets_returns_entries
def test_find_secrets_empty_on_clean_text
def test_mask_key
def test_mask_key_short_and_empty
def test_redactor_class
### tests/test_router.py
def make_providers
def ok_response
def make_router
def no_jitter
def first_key_only
def avoid_core_lock_deadlock
def provider_entry
def test_success_first_try
def test_key_rotation_on_401
def test_provider_failover
def test_cache_hit_on_identical_second_call
def test_retry_on_429_then_success
def test_all_providers_fail
def test_status_contains_only_masked_keys
def test_breaker_opens_after_threshold
### tests/test_secrets.py
def test_keys_are_loaded_from_process_values_without_side_effects
def test_provider_order_rejects_unknown_names_and_duplicates
def test_cli_and_server_modules_import_and_cli_parses
def local_server
def test_health_without_browser_origin
def test_same_origin_only_and_preflight_rejection
def test_remote_bind_requires_a_real_authenticated_gateway
def test_rebinding_host_is_rejected_even_without_origin
def test_completion_output_does_not_echo_provider_secrets
