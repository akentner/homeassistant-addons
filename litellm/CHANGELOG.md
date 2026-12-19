## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.114.2
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.114.2

6 PRs. 1 added, 1 fixed, 2 changed. 1 needs action

### Action required

- **Cost tracking and pricing:** Set `LITELLM_ENABLE_EXPERIMENTAL_SPEND_RECONCILIATION=true` or
  `LITELLM_ENABLE_EXPERIMENTAL_PROMPT_CACHE_ALERTS=true` to keep using either feature (#59822)

### Changes

- **Vertex AI and Gemini:** Changed Gemini request handling to read model behavior from `gemini_` cost map flags before
  the model name (#59507)
- **Cost tracking and pricing:** Changed spend reconciliation and prompt cache alerts to stay off unless their
  `LITELLM_ENABLE_EXPERIMENTAL_*` flag is on (#59822)
- **Keys, teams and auth:** Added `scim_settings.attribute_mapping.userName: user_id` so Entra SCIM updates stop hitting
  `DuplicateTargetEntries` (#59809)
- **Keys, teams and auth:** Fixed `POST /customer/new` returning 422 when a customer has per-model `model_rpm_limit` or
  `model_tpm_limit`, broken since v1.114.1 (#59803)

---

Backport #59605 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.114.1...v1.114.2)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.114.1
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.114.1

5 PRs. 5 fixed, 5 changed. 8 need action

### Action required

- **MCP:** Add your identity provider's host to `user_url_allowed_hosts` if MCP OAuth sign-in uses an internal address
  (#59548)
- **MCP:** If the gateway reaches the internet only through an HTTP proxy, set
  `litellm_settings.user_url_validation: false` (#59548)
- **MCP:** Set `token_url` or `registration_url` to the final URL if your OAuth token or registration URL redirects
  (#59548)
- **MCP:** Set the base URL or allowlist the host for OpenAPI-based MCP tools that call an internal or redirecting API
  (#59548)
- **MCP:** `litellm_settings.user_url_validation: false` restores the old MCP behavior but turns off all outbound URL
  checks (#59548)
- **Guardrails:** Read plain dict values in custom code guardrails, or set `full_request_metadata: true` on the
  guardrail (#59548)
- **Cost tracking and pricing:** Set `general_settings.bill_all_guardrail_entries_on_failure: true` to bill custom
  guardrail costs on failures (#59548)
- **Keys, teams and auth:** Send a `Content-Type` that matches the request body, mislabeled requests can now get 401 or
  403 (#59548)

### Changes

- **MCP:** Changed OAuth token and registration requests to reach internal addresses only when allowlisted (#59548)
- **MCP:** Changed OAuth token and registration requests to stop following redirects (#59548)
- **MCP:** Changed OpenAPI tool calls to stop following redirects to another host (#59548)
- **Guardrails:** Changed custom code guardrails to receive plain values, and `user_api_key_auth` is no longer passed
  (#59548)
- **Cost tracking and pricing:** Changed failed requests to leave out custom guardrail costs unless
  `bill_all_guardrail_entries_on_failure` is on (#59548)
- **Keys, teams and auth:** Fixed key settings not applying to requests whose `Content-Type` does not match the body
  (#59548)
- **Other:** Fixed JSON request bodies sent as UTF-16 failing with a 400 error (#59548)
- **Logging and observability:** Fixed spend log rows with a wrongly typed field being dropped, the field is now left
  empty (#59548)
- **Other providers:** Fixed Fireworks calls on `/v1/messages`, `generateContent` and Interactions dropping the
  FireRouter response headers (#59339) <sup>Also in [1.112.9](https://github.com/BerriAI/litellm/releases/tag/v1.112.9),
  [1.113.7](https://github.com/BerriAI/litellm/releases/tag/v1.113.7)</sup>
- **Deployment:** Fixed proxy startup failing with `TypeError: NoneType takes no arguments` without `a2a-sdk`, broken
  since v1.114.0 (#57905)

---

Backport #59347 · Backport #59376 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.114.0...v1.114.1)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.114.0
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.114.0

661 PRs. 84 added, 271 fixed, 44 changed, 23 improved, 2 removed. 9 need action

### Action required

- **Cost tracking and pricing:** Call the previous model by its own name if `gpt-sol-latest` or `gpt-astra-latest` must
  keep its old version (#56158)
- **Messages API:** Set a default effort to keep `medium`, since adaptive thinking with no effort now uses `high` and
  bills more output (#55707)
- **Routing and fallbacks:** Set key, team and JWT access, limits and budgets on the versioned model instead of its
  `latest` alias (#55226, #55762)
- **Keys, teams and auth:** Add `/fal_ai` to `allowed_passthrough_routes` on keys or teams that use it (#56050)
- **Keys, teams and auth:** Add an enterprise license or stop sending `model_max_budget` to `/user/update`,
  `/user/bulk_update` and `/customer/new` (#56058)
- **Anthropic:** Set `drop_params` on Opus 5.5, Fable and Mythos deployments if clients send `reasoning_effort: none`
  (#55848)
- **Azure:** Remove unsupported reasoning `mode` values from Azure requests or set `drop_params` (#56418)
- **Deployment:** Upgrade pip installs with `pip install 'litellm[proxy]==1.114.0'` so `meteorjson` installs, or the
  proxy fails to start (#57948)
- **Cost tracking and pricing:** Set `use_spend_logs_ledger: true` to keep every request on the SpendLogs ledger
  (#58604) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>

### Highlights

- **Cost tracking and pricing:** Added reconciliation of recorded spend against provider bills for OpenAI, Bedrock,
  Azure and Vertex AI (#55259)
- **Other providers:** Added Lyceum as a built-in OpenAI-compatible provider with cost logging (#55796)
- **Routing and fallbacks:** Added `stream_ttft_timeout` to bound time to first streamed output and trigger fallbacks
  (#55735)
- **Routing and fallbacks:** Fixed fallbacks not being tried for requests that use a `model_group_alias` (#55818)
- **Agents:** Added Okta application bindings to the dashboard agent detail view (#53606, #53607, #53609, #53613,
  #53615)
- **Performance:** Fixed proxy pods exhausting Postgres connections by draining spend deliveries all at once, broken
  since v1.111.0 (#56511)
- **Performance:** Fixed memory growth from legacy loggers collecting a finalizer on every request (#58121)
- **Other:** Fixed `Bad file descriptor` 500 `Connection error` on healthy requests under timeout load by requiring
  uvloop 0.23.0 (#54887)
- **Logging and observability:** Fixed Langfuse OTel v2 root observations logging raw prompts and replies despite
  redaction and `mask_input`, broken since v1.101.0 (#55716)
- **Keys, teams and auth:** Fixed the cached master key carrying one end user's budget and rate limits to later end
  users (#56015)

### All changes

<details><summary><b>OpenAI</b> (3)</summary>

- Fixed 400 on `/v1/chat/completions` for reasoning-only assistant messages sent with no `content` (#55539, #55615)
- Fixed `gpt-6-cyber` cache writes above 272K input tokens being billed at the short context rate (#55847)
- Fixed OpenAI wildcard model discovery ignoring `check_provider_endpoint`, gateway subpaths and `OPENAI_BASE_URL`
  (#55863)

</details>

<details><summary><b>Azure</b> (7)</summary>

- Fixed 400 for `reasoning_effort: none` on `azure/gpt-6.1-terra` (#55750)
- Fixed 500 on Azure file and fine-tuning calls that use config Entra ID credentials (#55908)
- Fixed `azure_ai` deprecation dates for `DeepSeek-V4-Flash-0731` and four Cohere rows (#56098)
- Fixed by-id response calls on Azure AI Claude returning an id format error instead of a not supported error, broken
  since v1.103.2 (#56146)
- Fixed Azure MAI image edits returning 400 when the request sends `n=1` (#56148)
- Changed Azure chat to prefer deployment Entra credentials over ambient keys, with API key optional for Foundry
  (#55821)
- Changed Azure chat to refuse unsupported reasoning `mode` objects unless `drop_params` drops them (#56418)

</details>

<details><summary><b>Anthropic</b> (8)</summary>

- Fixed spend being charged for Anthropic refusals that Anthropic does not bill (#54722)
- Fixed silent removal of unpaired advisor blocks under `drop_params` and slower history stripping (#55260)
- Fixed `drop_params` not stripping per-message `output_config.effort` on Claude models that reject it (#55803)
- Fixed `reasoning_effort` none not disabling thinking on Claude 5 models that think by default (#55848)
- Fixed `reasoning_effort` `xhigh` being rejected on Claude 5+ models newer than the cost map (#55880)
- Fixed Anthropic 400 when `thinking` is dropped but `clear_thinking_20251015` is kept (#55928)
- Fixed refusals from pass-through hosts other than `api.anthropic.com` being logged at $0 (#55941)
- Changed `claude-opus-4-8` to drop `speed=fast` with `drop_params` since Anthropic removed fast mode (#55288)

</details>

<details><summary><b>AWS Bedrock</b> (21)</summary>

- Added Amazon Ergo-1.0 on Bedrock to the cost map for global and us inference profiles (#55517)
- Added Bedrock Daybreak Blue GPT-6 Sol and Luna to the cost map (#55551)
- Added Bedrock `openai.gpt-6-cyber` with pricing for us, global and Mantle rows (#55594)
- Added a warning when a Bedrock application inference profile ARN has no `base_model` and logs $0 spend (#55634)
- Fixed Bedrock refusing unsupported `service_tier` values even when `drop_params` is set (#48860)
- Fixed under-billed spend on interrupted Bedrock `/v1/chat/completions` streams (#54542)
- Fixed S3 Vectors knowledge base hits sharing one filename, and `file_id` is now the file uri (#54575)
- Fixed Bedrock GovCloud prices for `gpt-5.6-luna`, `gpt-5.6-terra` and `gpt-5.4` to match AWS model cards (#55326)
- Fixed 400 from Bedrock Converse when sending `extra_body` (#55398)
- Fixed Bedrock Converse stripping `null` values from tool schemas on chat, Responses and `/v1/messages`, broken since
  v1.80.10 (#55598)
- Fixed `/v1/messages` stripping `cache_control` for Bedrock Nova models (#55813)
- Fixed native Llama streams losing token counts and reporting the wrong finish reason (#55890)
- Fixed `bedrock/openai/<model>` streaming returning empty deltas and zero usage (#56149)
- Fixed get, cancel and delete of stored Responses on Bedrock Runtime and Mantle (#56150)
- Fixed Bedrock `/v1/messages` failing for up to a minute when container credentials are refetched before expiry, broken
  since v1.111.0 (#56283) <sup>Also in [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)</sup>
- Fixed Bedrock flex and priority tier requests billing at the standard rate for 117 models (#56374)
- Fixed token counts on `bedrock/mantle/` models sending a failing request first and 404 or 400 on Mantle deployments
  (#56414)
- Fixed 400 `missing field messages` on Bedrock Invoke for Qwen3 and newer Mistral models (#56664)
- Fixed `bedrock/invoke` Mistral Large 2407 and Pixtral Large streams returning no text or usage (#56670)
- Changed GovCloud Opus 5 and Opus 4.8 profiles to use native structured output for `json_schema` requests (#55864)
- Improved the thinking 400 for an inference profile ARN without `base_model` to name `base_model` (#53487)

</details>

<details><summary><b>Vertex AI and Gemini</b> (29)</summary>

- Added cost tracking for `gemini/gemini-4-live` and `gemini/gemini-4-live-translate` (#55746)
- Added cost tracking for `vertex_ai/deepseek-ai/deepseek-v4.1-flash-1017-maas` (#55747)
- Added `usage.cost` to completed Google Interactions status reads on `GET /v1beta/interactions/{id}` (#56090)
- Added word timestamps, speakers and duration for `vertex_ai/gemini-3.5-transcribe` (#56147)
- Fixed Vertex `gemini-3.5-transcribe-live` realtime sessions closing with 1007 on audio-first clients (#54657)
- Fixed `/v1/messages` with `cache_control` failing on Gemini 4 because LiteLLM tried to create a cache (#54999)
  <sup>Also in [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed streamed Vertex and Gemini Interactions pass-through calls logging 0 tokens and $0 spend (#55217)
- Fixed `/model_group/info` returning null `supported_reasoning_efforts` for Gemini 2.5 and 3.x models (#55246)
- Fixed Gemini audio and video slice fields being dropped on chat completions and Responses calls (#55283)
- Fixed Discovery Engine rank pass-through calls recording zero spend (#55284)
- Fixed Vertex Gemini batch rows failing on `json_schema` `anyOf` branches with different keys (#55294)
- Fixed background Interactions pass-through calls logging $0 by billing them to the key that created them (#55311)
- Fixed failed Vertex batches returning `errors: null` instead of the job error (#55340)
- Fixed Gemini image generation rejecting native `b64_json` and returning null image render settings (#55388)
- Fixed Vertex `responseId` missing from streamed `/v1/messages` and `:streamGenerateContent` request logs (#55577)
- Fixed Vertex pass-through Lyria music calls logging $0 spend (#55825)
- Fixed `KeyError: 'args'` on Vertex Gemini streams with `streamFunctionCallArguments` (#55886)
- Fixed `max_output_tokens` on Vertex `deepseek-v4.1-flash` MaaS rows being higher than Vertex accepts (#56042)
- Fixed interaction poll requests sending Gemini or Vertex credentials to hosts other than the provider's own (#56049)
- Fixed `500 APIConnectionError: 'choices'` when a Vertex MaaS model answers HTTP 200 with an error body (#56093)
- Fixed `enable_pre_call_checks` rejecting valid Gemini tool conversations over `tool_call_id` thought signatures
  (#56178)
- Fixed `gemini-omni-1.1-flash` video output being overbilled by about 45%, now priced at Omni 1.2 rates (#56179)
- Fixed native Vertex Live transcription not being billed when Vertex omits usage (#56315)
- Fixed text input tokens on `vertex_ai/gemini-3.5-transcribe` being billed at $0 (#56330)
- Fixed Vertex Claude `/v1/messages` follow-up turns re-billing prompt cache writes (#56544)
- Fixed `/v1/audio/speech` ignoring `instructions` for Gemini TTS models (#56592)
- Changed `gemini/gemini-4-argon` and `gemini/gemini-4-carbon` to the December 2026 prices, double the earlier rates
  (#55276, #55357, #55358)
- Improved Vertex batch upload errors to list every key and nesting level BigQuery cannot load (#55319)
- Removed Imagen image generation support, since Google has retired the models (#55892)

</details>

<details><summary><b>Other providers</b> (45)</summary>

- Added forwarding of Copilot-supported `anthropic-beta` headers to `github_copilot` on `/v1/messages` (#54099)
- Added Fireworks Inkling 2 Mini pricing so requests are no longer logged at $0 spend (#55170)
- Added Fal `bytedance/seed-audio-1.5/video-translation` pricing at $0.90 per minute of video (#55206)
- Added Replicate `prunaai/p-video-2-pro-lipsync` pricing (#55354)
- Added `reasoning_content` support for SAP messages (#55404)
- Added Gnani Timbre text to speech models `gnani/timbre-v3.0` and `gnani/timbre-v2.5` on `/v1/audio/speech` (#55586)
- Added structured output support flag for `huawei_maas/deepseek-v4.1-flash-1017` (#55620)
- Added Lyceum as a built-in OpenAI-compatible provider with cost logging (#55796)
- Added Mistral `mistral/zai-glm-5-4` pricing so spend is tracked and `reasoning_effort` is accepted (#55797)
- Added Runway `runwayml/eleven_v4_turbo` text to speech pricing (#55808)
- Added mode, limits and capability flags for `nvidia_nim/thinkingmachines/inkling-2-small` (#55859)
- Added `together_ai/stepfun-ai/Step-5` pricing and exact `together_ai/tencent/Hy4` prices (#55860)
- Added Zoom Scribe speech-to-text on `/v1/audio/transcriptions` (#55885)
- Added `/fal_ai` pricing for Tripo, Meshy and Hunyuan 3D models from fal's billable units (#55888)
- Added Seltz as a search provider for `search()` and `search_tools` (#55925)
- Added Fal FLUX 3.1 Image and FLUX 3.1 Image Fast pricing (#56080)
- Added Cloudflare Workers AI image generation on `/v1/images/generations` (#56145)
- Fixed ElevenLabs transcription failing with 400 when sending `keyterms` or other list params (#53374)
- Fixed 400 on per-user GitHub Copilot models in responses mode through the Responses bridge (#54093) <sup>Also in
  [1.108.27](https://github.com/BerriAI/litellm/releases/tag/v1.108.27)</sup>
- Fixed GitHub Copilot ignoring system instructions sent as text blocks by sending text-only ones as one string (#54094)
- Fixed GitHub Copilot prompt cache read and write counts missing from usage (#54096)
- Fixed GitHub Copilot Chat rejecting the Artifact tool's Unicode regex patterns (#54103)
- Fixed Cohere v2 chat returning 422 on tools with `strict` and on replayed tool call `index` (#55254)
- Fixed Baseten `baseten-bison-latest` input limit, now 135168 tokens instead of 32768 (#55267)
- Fixed Perplexity agent models rejecting chat tools and `web_search_options` with 400 (#55310)
- Fixed `runwayml/kling_4` pricing to the list rate now that the Runway promo has ended (#55355)
- Fixed `hosted_vllm` rerank requests always costing $0 (#55433)
- Fixed 404 on OpenRouter image-only models for image generation and image edit (#55627)
- Fixed `github_copilot` token limits reporting 200k when Copilot accepts about 1M (#55765)
- Fixed replaying Ollama tool calls with glued JSON arguments failing with 500 or 400 (#55781)
- Fixed Perplexity 400 on assistant messages with empty `content` (#55841)
- Fixed `databricks/system.ai.kimi-k3` being tracked at $0 by adding its prices (#55861)
- Fixed 500 on async `stream: true` calls to `aiohttp_openai/` models, broken since v1.57.2 (#55876)
- Fixed Mistral `model_length` stops returning `finish_reason` `stop` instead of `length` (#55998)
- Fixed DeepInfra rerank requests with a token price recording $0 spend (#56115)
- Fixed Baseten `GLM-5.4` cached input price to $0.18 per 1M tokens (#56199)
- Fixed Moonshot Kimi K3 `tool_choice` so named and `required` choices force a tool call (#56335)
- Fixed GitHub Copilot shared login stalling every request on a worker when GitHub is slow, broken since v1.110.0
  (#56338)
- Fixed `/mistral` pass-through dropping client `metadata` on chat completions (#56520)
- Fixed hosted vLLM per-request `metrics` missing from the final streamed usage chunk (#56535)
- Fixed streamed Snowflake chat models reporting estimated tokens instead of the usage Snowflake returns (#56541)
- Fixed retired ai& DeepSeek V4 Pro and Qwen3.6 27B models missing from `/model/deprecations` (#56600)
- Fixed Fireworks router spend logs: they now show the served model, not `auto`, and the cost Fireworks reports (#57642)
  <sup>Also in [1.113.2](https://github.com/BerriAI/litellm/releases/tag/v1.113.2)</sup>
- Changed Together cost map entries for five models now served only on dedicated endpoints (#54618)
- Changed W&B `DeepSeek-V4.1-Flash` output price to $0.59 per 1M tokens (#56129)

</details>

<details><summary><b>Chat completions</b> (8)</summary>

- Added a warning log when `drop_params: true` drops unsupported params (#55906)
- Fixed 500 on unknown chat content part types or wrong-typed completions `prompt`, which now return 400 (#55003)
- Fixed 500 on `/v1/completions` with `response_format` or `tools` for vLLM and Azure text models (#55158)
- Fixed 422 from strict Responses backends when a chat tool result is a plain string (#55224)
- Fixed JSON integers beyond 64 bits being rounded in request bodies, so the exact digits reach the provider (#55400)
- Fixed 500 on a non-list `messages` or `input`, which now returns 400 naming the field (#56180)
- Changed flat backend error bodies to relay a plain `error.message`, `error.param` and the backend's own `type`
  (#55166)
- Changed opencode requests to default `drop_params` on instead of returning a 400 (#55912)

</details>

<details><summary><b>Responses API</b> (17)</summary>

- Fixed `/v1/responses` logs dropping `function_call` and `function_call_output` input items (#54253)
- Fixed Responses and realtime turns not being refused over TPM on the legacy limiter (#55315)
- Fixed 400 on `/v1/responses` follow-ups after a Claude web search turn (#55327)
- Fixed Responses WebSocket turns not charging or enforcing the team PTU share (#55339)
- Fixed 500 `got multiple values for keyword argument` on bridged `/v1/responses` with extra body fields (#55348)
- Fixed 400 on Codex heartbeats with no call id when routed to Claude (#55369)
- Fixed null call id and `stream` on streamed pass-through `/v1/responses` logs, broken since v1.98.0 (#55468)
- Fixed 400 when replaying Gemini tool calls with thought signatures to OpenAI, Azure or Bedrock Mantle (#55725)
- Fixed `usage.speed` being dropped on `/v1/responses` bridged to chat providers (#55767)
- Fixed `usage.cost` being null on non-streaming `/v1/responses` (#55845)
- Fixed Codex missing `web_search` on stock GPT entries by disabling `use_responses_lite` (#55913)
- Fixed `reasoning.effort` being refused for Router deployments of custom `openai/<id>` models (#56048)
- Fixed `/v1/responses` 400 `invalid_encrypted_content` by resending once without encrypted reasoning (#56096)
- Fixed `health_check_max_tokens` being ignored by `mode: responses` health checks (#56384)
- Changed `background: true` on bridged chat completions to be rejected unless the provider streams it live (#54357)
- Changed `previous_response_id` follow-ups on redacted sessions to return 400 instead of dropping earlier turns
  (#54636)
- Changed bridged `/v1/responses` to return 400 for a message without a `role` instead of treating it as a user turn
  (#56421)

</details>

<details><summary><b>Messages API</b> (5)</summary>

- Added gateway serving of `/v1/messages` for deployments that set `model_info.mode` to `chat` or `completion` (#55457)
- Fixed Claude Code effort being capped by the thinking budget and made adaptive thinking with no effort use `high`
  (#55707)
- Fixed 500 `'role'` on bridged `/v1/messages` for a missing or invalid role, which now returns 400 (#56416)
- Fixed `/v1/messages` streams billing only output tokens when the final usage sends input and cache counts as null or
  0, broken since v1.113.0-rc.1 (#57279)
- Improved `/v1/messages` handling when `encrypted_content_affinity` is set by no longer sending all requests to Python
  (#56233)

</details>

<details><summary><b>Realtime</b> (2)</summary>

- Added `session.reasoning.effort` on `/v1/realtime` as the Gemini Live thinking level (#55869)
- Added `elevenlabs/scribe_v3_live` realtime transcription on `/v1/realtime` (#56030)

</details>

<details><summary><b>Embeddings, images and audio</b> (2)</summary>

- Fixed OpenAI per-character speech spend ignoring whitespace characters (#53297)
- Fixed 400 on `b64_json` for Gemini and Vertex image edits, and Bedrock and Azure AI FLUX image generation (#55855)

</details>

<details><summary><b>Batches and files</b> (8)</summary>

- Added `batch_enqueued_token_limit` in `model_info` to share one batch token budget per model across callers (#55618)
- Fixed spend logs for `?model=` file uploads using the provider's raw file id instead of the returned file id, broken
  since v1.113.0 (#55331) <sup>Also in [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed Bedrock file reads failing for uploads approved through teams (#55529)
- Fixed `track_unmanaged_batch_cost` billing whoever checks a finished unmanaged batch instead of its creator (#55632)
- Fixed `POST /openai/batches` and Azure batch routes accepting another caller's `input_file_id` (#56047)
- Fixed 422 on Anthropic SDK uploads to `/anthropic/v1/files` that send no `purpose` (#56166)
- Fixed batch input file ownership checks being skipped on Azure model group pass-through routes (#56296)
- Changed `POST /v1/batches` to return 403 for an `input_file_id` that another key or team uploaded (#55617)

</details>

<details><summary><b>Vector stores</b> (1)</summary>

- Fixed project vector store allowlists not applying to `/v1/rag/query` and other vector store routes (#57446)

</details>

<details><summary><b>Token counting</b> (2)</summary>

- Fixed `/utils/token_counter` returning 400 on `input_audio` content blocks (#55862)
- Fixed xAI grok token counts using OpenAI's tokenizer (#56661)

</details>

<details><summary><b>MCP</b> (16)</summary>

- Added per-server MCP credential resolution from the caller's granted profiles (#54833)
- Added `traceparent` propagation on upstream MCP HTTP requests so server spans join the client trace (#55350)
- Added opt-in `forward_client_meta` to pass client `params._meta` to upstream MCP servers (#55741)
- Added optional rerank model re-ranking of `mcp_tool_search` results (#55799)
- Fixed MCP OAuth token refresh colliding across replicas and invalidating sessions by coordinating through Redis
  (#54808) <sup>Also in [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed repeated OAuth sign-in prompts and 500/503 loops when MCP token refresh fails (#54810) <sup>Also in
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed dead MCP OAuth grants still showing as connected in the UI (#54812) <sup>Also in
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed upstream 401 on a revoked OAuth access token failing instead of refreshing once (#54814) <sup>Also in
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed managed OAuth reauthentication failures from upstream 401 being returned as 200 tool errors (#54815) <sup>Also
  in [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed manual MCP OAuth disconnect wiping a fresh sign-in (#54816) <sup>Also in
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed MCP OAuth scope refusal notes being lost for prompts and resources (#55550)
- Fixed misleading `missing session id` error when MCP `initialize` has no request ID (#56114)
- Fixed MCP bridge grants being sealed outside the FIPS provider when `fips_mode` is on (#57979)
- Changed the built-in LiteAdmin MCP server to authorize tools with the caller's LiteLLM credentials (#55591)
- Changed `x-mcp-debug-outbound-url` to show only the upstream origin without path, query or credentials (#56446)
- Improved `tools/list` speed, which added up to about a second per listing with many servers and tools (#56880)
  <sup>Also in [1.112.4](https://github.com/BerriAI/litellm/releases/tag/v1.112.4)</sup>

</details>

<details><summary><b>Agents</b> (10)</summary>

- Added `workload_principal_id` to agent identity bindings for Okta agents (#51238)
- Added a JWT issuer setting to opt in to Okta agent identity for managed agents (#53605)
- Added Okta application bindings to the dashboard agent detail view (#53606, #53607, #53609, #53613, #53615)
- Added Okta app identity bindings to the agent create, update and response models (#55553, #55554, #55555)
- Added opt-in forwarding of verified caller tokens to runtimes in `agentcore_caller_token_runtime_arns` (#55595)
- Fixed one unreadable database agent row removing every loaded agent (#53448)
- Fixed AgentCore A2A sessions being shared between custom-auth users with the same context ID (#55596)
- Fixed ID-JAG token redemption failing for Okta agents with a custom required scope (#57292)
- Fixed 403 on delegated and on-behalf-of managed agent calls when role-based access control is enabled (#57293)
  <sup>Also in [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)</sup>
- Changed `/v1beta/agents` to apply request field rules to `litellm_params_template`, so fields like `api_base` return
  400 (#56311)

</details>

<details><summary><b>Guardrails</b> (9)</summary>

- Added image attachment to the guardrail Test Playground (#55585)
- Fixed Presidio skipping PII in tool call arguments of request history on `/v1/chat/completions` and `/v1/messages`
  (#55332)
- Fixed `JSONDecodeError` on streamed chat chunks with Azure text moderation or LLM Guard, broken since v1.81.9 (#55695)
- Fixed guardrails skipping streamed `/a2a/{agent}` replies and A2A 1.0 text parts (#55722)
- Fixed auto mode classifier dropping earlier user approvals and added classifier prompt and transcript settings
  (#55757)
- Fixed `/v1/ocr` returning 500 when a guardrail runs with the `otel` callback, broken since v1.102.0 (#55870)
- Fixed Lakera flagged prompts reaching the model when `category_thresholds` has no threshold for the flagged category
  (#56108)
- Fixed `tool_permission` denials rebuilding Anthropic streams and losing ids, usage and `mcp_tool_use` blocks (#56133)
- Changed adding `opted_out_global_guardrails` to keys and teams to proxy admins only (#57158)

</details>

<details><summary><b>Caching</b> (4)</summary>

- Fixed Redis Cluster proxies logging `Unclosed` errors every 10 minutes per worker, broken since v1.106.0 (#56204)
- Fixed Azure Redis with a client ID not using AKS Workload Identity, so workers missed each other's keys (#58394)
  <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7),
  [1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)</sup>
- Changed exact response cache entries to be kept per caller instead of shared across callers (#57168)
- Improved Rust gateway to serve Redis response caching for `/v1/messages` natively and honor `supported_call_types`
  (#55434, #55440, #55441, #55442)

</details>

<details><summary><b>Routing and fallbacks</b> (14)</summary>

- Added `stream_ttft_timeout` to bound time to first streamed output and trigger fallbacks (#55735)
- Fixed least-busy routing treating router, alias and wildcard deployments as idle (#54171)
- Fixed OpenAI realtime deployments with a rejected key never cooling down in the router (#54660)
- Fixed latency-routed sessions staying pinned to exhausted deployments instead of moving to spare ones (#54998)
- Fixed latency routing undercounting successful requests and tokens across workers (#55015)
- Fixed failed attempts with billed tokens not counting toward deployment TPM and TPD limits (#55450)
- Fixed auto-router configs the router cannot load being saved, which caused 500 on `/model/new` (#55573)
- Fixed wildcard routes doubling a literal `*` and matching past newlines in the model name, broken since v1.110.0-rc.2
  (#55727)
- Fixed fallbacks not being tried for requests that use a `model_group_alias` (#55818)
- Fixed model group TPM and RPM limits being skipped for calls made by `model_info.id` (#55853)
- Fixed HTTP 500 instead of the original 429 when a local TPM limit hits dictionary-form fallbacks (#56031)
- Fixed router rejecting embeddings that fit the context window due to chat framing tokens (#56183)
- Changed provider `latest` aliases to resolve to the versioned config model before auth, spend and limits (#55226,
  #55762)
- Changed duplicate adaptive routers with the same name and tags to return 409 instead of saving a hidden row (#55412)

</details>

<details><summary><b>Cost tracking and pricing</b> (51)</summary>

- Added `gmi/tencent/hy4-flash` pricing and fixed Bedrock GovCloud Llama 3 `max_input_tokens` (#55247)
- Added reconciliation of recorded spend against provider bills for OpenAI, Bedrock, Azure and Vertex AI (#55259)
- Added missing Mistral, Perplexity and Jina cost map rows and corrected Fireworks, NIM, Azure and Together values
  (#55279)
- Added `scheduled_pricing` so cost map prices switch on a set date without a reload (#55376)
- Added pricing for Gemini 4 Live, Mistral and Nebius GLM-5.4 and corrected Fireworks and Together prices (#55779)
- Added `scx-ai/GLM-5.4` and Azure `grok-4-1-fast` Data Zone prices and corrected Azure and Mistral model data (#55875)
- Added the December 23, 2026 retirement date to `chatgpt/gpt-5.6-sol` and `chatgpt/gpt-5.6-terra` (#56033)
- Added Databricks priority rates for 13 models and Grok promotional and long context pricing (#56078)
- Added the 2026-12-18 retirement date to `github_copilot/mai-code-1.1-flash` (#56079)
- Added pricing for 43 more fal 3D endpoints billed through the `/fal_ai` pass-through (#56091)
- Added the 4K rate to `runwayml/kling_4` so 4K generations are no longer billed at the 720p rate (#56286)
- Added `price_subscriptions_at_api_rates` to show subscription traffic spend at API rates instead of $0 (#56313)
- Added `fal-ai/rife/exr` pricing, Realtime vision flags and Azure Government retirement dates (#56346)
- Added a 2026-12-18 deprecation date for `together_ai/reflection/Beam-1.0-501B-A23B` (#56375)
- Added pricing for three Fal endpoints so `/fal_ai` stops refusing them with 400 (#56376)
- Fixed deployments that only override service-tier prices billing the rates they leave out at $0 (#54476)
- Fixed Databricks priority image rates and updated model prices and limits across many providers (#54742)
- Fixed `web_search_options` searches on Responses-served chat billing only the last call (#55304)
- Fixed the startup warning that wrongly said unpriced cache tokens cost $0 (#55305)
- Fixed spend not logged when `model_map_information` is excluded and `use_spend_logs_ledger` is false (#55313)
- Fixed blocked streams being unbilled or billed $0 when the client disconnects, broken since v1.113.0-rc.1 (#55346)
- Fixed $0 cost for cancelled or timed-out requests on cost-map deployments (#55429)
- Fixed `KeyError: 'metadata'` dropping spend rows when `standard_logging_payload_excluded_fields` excludes `metadata`
  (#55496)
- Fixed custom rates at undeclared thresholds like 256k not being billed and causing a 400 on chat completions (#55592)
- Fixed spend write retry backlog growing when one busy team's lock times out a whole batch, broken since v1.111.0
  (#55601)
- Fixed stale cost map prices, added Baseten GLM-5.4 and `supports_web_search` on Perplexity Agent rows (#55690)
- Fixed SDK streamed calls reporting `response_cost` as 0.0 after the stream ends (#55723)
- Fixed per-model budgets not charged when `standard_logging_payload_excluded_fields` excludes `metadata` (#55764)
- Fixed video create spend rows being dropped when a status poll shares the same `request_id` (#55773)
- Fixed Bedrock Nova prompt cache writes being billed at the input rate instead of $0 (#55800)
- Fixed $0 spend logged for deployments whose `model_info` names another provider, broken since v1.110.0 (#55805)
- Fixed `github_copilot/gemini-4-argon` billing at the ended promo price and added `nvidia_nim` inkling-2-small (#55829)
- Fixed user, end user and tag spend being lost when a cached row was evicted during an update (#55952)
- Fixed Bedrock `gpt-5.6-sol` rows still billing the promotional rate after it ended (#55974)
- Fixed managed batch cost events missing the key's project, which left project spend at 0 (#56044)
- Fixed code interpreter requests reporting tokens and cost for only one model round instead of all rounds (#56117)
- Fixed Databricks Grok pricing to move to regular rates when the promotion ends on January 31, 2027 (#56160)
- Fixed video generation billing ignoring a custom `output_cost_per_second` set in `litellm_params` (#56253)
- Fixed User Usage exports moving historical spend to a new key owner after the key changes owners (#56310)
- Fixed `completion_cost` ignoring upstream proxy cost and cache hits, now matching spend logs (#56379)
- Fixed scheduled catalog price tiers overwriting a registered flat rate when the tier took effect (#56688)
- Fixed `/v1/messages` retries and fallbacks being billed at the wrong deployment's price, broken since v1.113.0
  (#57490) <sup>Also in [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)</sup>
- Fixed `use_spend_logs_ledger: false` still running the spend delivery drain and retries on every flush (#58203)
- Changed `gpt-5.6-sol` pricing to OpenAI's regular price now that the promotion has ended (#55425)
- Changed Databricks Gemini 4 Argon, Carbon and GPT-5.6 Sol to post-promo prices and priced Gemini 4 Neon (#55622)
- Changed Perplexity Gemini 4 Agent API prices from the expired introductory rates to current rates (#56064)
- Changed `gpt-sol-latest` and `gpt-astra-latest` to resolve to GPT-6.2 and bill at its rates (#56158)
- Changed `scheduled_pricing` to refuse an `effective_at` that is a bare date with no time (#56321)
- Changed spend ledger deliveries to drain from one leader pod, with `LITELLM_ACCOUNTING_DELIVERY_ENABLED` to opt out
  (#58244)
- Changed spend tracking back to the spend queues for Python-served requests, unless `use_spend_logs_ledger: true`
  (#58604) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>
- Improved catch-up of retried spend deliveries by applying them in batches (#56057)

</details>

<details><summary><b>Logging and observability</b> (22)</summary>

- Added verified `agent_actor_chain` for delegated agent calls to spend logs (#53450)
- Fixed single-string `callbacks`, `success_callback` and `failure_callback` settings loading wrongly (#45599)
- Fixed OTel v2 exporting no FastAPI server span when the proxy runs under `ddtrace-run` (#54016) <sup>Also in
  [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)</sup>
- Fixed tracebacks printing as plain text with `JSON_LOGS=true` and token count errors logged on every request (#54603)
- Fixed `routing_decision.*` Prometheus labels reading `None` and failure counters ignoring custom labels (#54604)
- Fixed rejected `/v1/decisions`, `/v1/systemone` and `/v1/responses` calls logging placeholder or blank input (#54904)
- Fixed `litellm_overhead_with_guardrails_latency_metric` counting pre-call guardrail time twice (#55225)
- Fixed a spurious performance alerts ended early warning when another worker holds the run lock (#55370)
- Fixed Langfuse OTel v2 root observations logging raw prompts and replies despite redaction and `mask_input`, broken
  since v1.101.0 (#55716)
- Fixed `redact_user_api_key_info: true` being ignored for key identity on OTel v2 spans (#55724)
- Fixed Langfuse counting request root and route spans as generations instead of spans (#55726)
- Fixed `litellm_dynamic_limiter_borrowed_tokens` skipping the request that just settled (#55846)
- Fixed `OTEL_METRIC_EXPORT_INTERVAL` being ignored by the OTel metric readers (#55868)
- Fixed spend logs being lost when prefix hashes disagree with the recorded prompt token count (#55877)
- Fixed custom request headers missing from failure callbacks for keys rate limited with an early 429, broken since
  v1.108.11 (#56009)
- Fixed empty `model_group` and `model_id` in spend logs when router metadata is missing (#56055)
- Fixed message redaction turning decisions and extraction responses into dicts that callbacks could not read (#56152)
- Fixed false callback failure errors for interaction polls, deletes, cancels and video content downloads (#56154)
- Fixed orphan OTel traces exported per request when `LITELLM_OTEL_EMIT_BACKGROUND_SERVICE_SPANS=false` (#56239)
- Fixed 429 failure callbacks losing the caller's `x-litellm-trace-id` for rate limited keys, broken since v1.111.0
  (#56285)
- Changed Datadog latency metrics to distributions and dropped the empty `HOSTNAME` tag (#39494)
- Changed Datadog `litellm.request.total_latency` to include auth and pre-call hook time (#55223)

</details>

<details><summary><b>Keys, teams and auth</b> (54)</summary>

- Added verified actor chain attribution for Okta on-behalf-of tokens and refusal of malformed actor claims (#53449,
  #53610, #53611, #53612, #56439)
- Added a per-call audience override in `authorize_jwt` for per-server MCP audiences (#55146)
- Added `budget_limits` support to the Terraform `litellm_team` resource (#55240)
- Added `/team/key/bulk_generate` to create one key per team member (#55272)
- Added env vars to customize the text of invitation, key creation and key rotation emails (#55811)
- Added `soft_budget_crossed` alerts for tags and model access groups that have a `soft_budget` (#56063)
- Added sign-in through the gateway login with a team picker and a short-lived DPoP-bound credential (#56258)
- Added `user_role` to the gateway sign-in `/token` response (#56347)
- Fixed `/organization/member_delete` leaving the removed user on the organization's teams with working keys (#49904)
- Fixed 401 on JWT requests when the IdP JWKS endpoint answers 5xx or 429 by serving stale keys (#52975)
- Fixed key update and regenerate dropping `upperbound_key_generate_params` limits (#53369)
- Fixed team member keys ignoring a shorter requested `duration` on `/key/generate` (#54925)
- Fixed Entra SCIM user lookups looping on 409 and unsupported filters returning every user (#55006)
- Fixed team missing from a roster member's user record after an IdP group push through SCIM (#55109)
- Fixed a Postgres key lookup after every request with `custom_auth` and no alias or user id, broken since v1.92.0
  (#55235)
- Fixed 500 on team member key calls when the team has daily activity route permissions (#55243)
- Fixed CLI and Claude Code gateway sign-in on password login and custom UI SSO handlers (#55334)
- Fixed bulk-created users getting a default-team budget that never resets instead of the team member budget (#55337)
- Fixed one failed budget alert destination blocking or delaying delivery to other destinations (#55641)
- Fixed `budget_id` changes on `/organization/update` and `/project/update` and made `/tag/update` partial (#55830)
- Fixed false `budget_exceeded` after a client leaves an unbilled stream once output started (#55871)
- Fixed `/team/key/bulk_update` not applying the per-key permission checks of `/key/update` (#55882)
- Fixed `fail_closed_budget_enforcement` still admitting calls on cached spend when the database is down (#55883)
- Fixed `/user/update` resetting a custom budget when it resends the `internal_user` role (#55884)
- Fixed members with a temp budget increase being uncapped when the team member budget is 0 or null (#55938)
- Fixed the cached master key carrying one end user's budget and rate limits to later end users (#56015)
- Fixed key generation accepting null values for fields listed in `required_params` (#56046)
- Fixed scheduled budget resets clearing spend with an outdated budget after a concurrent edit (#56059)
- Fixed `model_max_budget` on organizations, tags and projects being stored but not enforced (#56069)
- Fixed customers on a key's `end_user_budget_id` never resetting when that budget's window closes (#56074)
- Fixed `/project/update` budget edits changing the budget of other projects that share the same budget row (#56075)
- Fixed budget alerts missing hard refusals, email-only setups, stale key spend and soft-budget owners (#56113)
- Fixed `oidc_userinfo_enabled` not adding UserInfo claims to verified JWTs, which caused 403 on team mapping (#56162)
- Fixed `/invitation/new` with the master key failing before the first Admin UI login (#56238)
- Fixed non-admins setting `throttle_on_budget_exceeded` inside key `metadata` and on `/key/regenerate` (#56304)
- Fixed end user default max budget not being reserved on master key requests (#56314)
- Fixed a key's default end-user budget tier closing and resetting customers outside that key (#56328)
- Fixed 401 on key-bound credentials when a load balancer ends TLS in front of the gateway (#56378)
- Fixed invite links staying usable after `expires_at` until UTC midnight (#56445)
- Fixed team admins seeing every team of a user on `GET /v2/user/info` instead of only shared teams (#56447)
- Fixed 401 on new virtual keys and startup failures behind transaction poolers like PgBouncer, broken since v1.112.0
  (#56466, #58069) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7),
  [1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)</sup>
- Fixed key model allowlists not applying to custom auth keys when `custom_auth_run_common_checks` is on (#57144)
- Fixed internal users who sign in through OAuth2 Proxy getting no role on role-scoped routes (#57147)
- Fixed keys with a stored `config` skipping key model and fallback checks (#57149)
- Fixed org admins being able to delete proxy admin accounts through `/user/delete` and bulk delete (#57155)
- Fixed `/token` accepting gateway authorization codes that were minted for another purpose (#57187)
- Fixed `/user/info` returning stored team callback settings in its team rows (#57445)
- Fixed personal keys with no model list showing the whole model catalog instead of the owner's models (#57447)
- Fixed `reject_clientside_metadata_tags` not rejecting JSON-string `metadata.tags` when `baggage` maps tags (#57623)
- Fixed key and team access settings applying unevenly to MCP tool selection, pass-through and team guardrails (#58930)
  <sup>Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32)</sup>
- Changed model-less JWT requests with only unknown teams to return 403 under `enforce_team_based_model_access` (#54929)
- Changed `/fal_ai` pass-through to require `allowed_passthrough_routes` on the key or team (#56050)
- Changed `model_max_budget` on `/user/update`, `/user/bulk_update` and `/customer/new` to require an enterprise license
  (#56058)
- Changed `/audit` endpoints to require the proxy admin or proxy admin viewer role (#57202)

</details>

<details><summary><b>Admin UI</b> (23)</summary>

- Added a [BETA] Enable Moyai admin setting to hide Moyai (#49976)
- Added a typed confirmation before removing an organization member (#54943)
- Added a search box and provider filter to the LLM Credentials tab (#55002)
- Added a Prompt Caching tab to the Usage page comparing cache hit rates across models (#55251)
- Added a team page action that creates a key for every member (#55328)
- Added Okta agent identity registration and editing in the dashboard (#55556, #55557, #55558)
- Added multi-select bulk actions to a team's keys table (#55583)
- Added a Bulk add members button to the team Members tab (#55612)
- Added per-model TPM and RPM limit editors to the key create and edit forms (#56019)
- Added a gateway Wrapped recap shown to proxy admins after upgrade (#56107)
- Added the selected time zone to Request Logs filters and timestamps (#56575)
- Fixed spend logs Cost sort for session-grouped rows to use the session total (#55232)
- Fixed Logs queries running after the caller leaves and a blank 500 on Prisma read timeout (#55366)
- Fixed newly created auto routers not showing in the list without a reload on multi-worker proxies (#55664)
- Fixed budget window hint saying weekly windows reset on Sunday instead of Monday (#55878)
- Fixed Test Connect failing with an auth error when a model has custom pricing set (#55887)
- Fixed `GET /wrapped/summary` returning 404 on componentized deployments (#56436)
- Changed Budgets page text to say budgets apply to keys, customers, organizations, projects and tags (#55772)
- Changed Create Key form to group budget and rate limit fields under collapsible sections (#55826)
- Changed the Budgets page subheading to describe budgets as reusable templates (#56339)
- Changed LiteLLM Wrapped to open from Home with more insights and LinkedIn and X sharing (#56352)
- Changed Usage prompt caching alerts to link to the caching toggle and flag fewer models (#56356)
- Improved the models table to fill the page height and offer 100 rows per page (#53051)

</details>

<details><summary><b>Lens</b> (6)</summary>

- Added Lens privacy controls for users and admins to the dashboard (#56062, #56084)
- Added Lens as a built-in MCP server in the MCP gateway (#56100)
- Fixed native OTLP still reaching Lens through the gateway when Lens is off for a key or team (#56054)
- Fixed Lens privacy fallback during slow Redis and user IDs containing `/` in exclusions (#56559)
- Improved Lens by caching user privacy decisions in the auth cache before exporting telemetry (#56401)
- Improved Lens to retry stalled connections and keep the selected page, audience, date and trace (#56482)

</details>

<details><summary><b>Deployment</b> (24)</summary>

- Added a `lint_config --strict` check for `model_info` `supports_*` flags that are null or quoted text (#55361)
- Added `--reset_pipelined_requests` to reset a connection when a request arrives before the last response ends (#56367)
- Added safer rolling upgrades: migrations that drop or swap keys wait until every pod has been on the new version an
  hour (#57621)
- Fixed startup index check leaving `lock_timeout` and `statement_timeout` changes on pooled database connections
  (#55233)
- Fixed import crash when the root filesystem is read-only and no temp directory is usable (#55719) <sup>Also in
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed `/ui` trailing-slash redirects using the upstream Host header behind Host-rewriting proxies (#55794)
- Fixed `lite` TLS failures behind proxies by verifying against the system trust store (#55817)
- Fixed the FIPS image decrypting the Redis TLS client key outside the AWS-LC FIPS module (#55972)
- Fixed `sslmode=verify-ca` checking the hostname in the Rust pool and returning 503 `no_db_connection`, broken since
  v1.112.0 (#56043) <sup>Also in [1.112.3](https://github.com/BerriAI/litellm/releases/tag/v1.112.3),
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed proxy startup crash with Prometheus on read-only hosts that have no temp directory (#56056)
- Fixed respawned workers failing their first database connect with an expired token (#56094)
- Fixed key auth failing with 503 through a stock PgBouncer when using the Rust DB pool, broken since v1.112.0 (#56231)
  <sup>Also in [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed hostname check under `libpq_sslmode=verify-ca` after a database token refresh (#56307) <sup>Also in
  [1.112.3](https://github.com/BerriAI/litellm/releases/tag/v1.112.3),
  [1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)</sup>
- Fixed the native database pool ignoring `connect_timeout` and `database_connect_timeout` (#56443) <sup>Also in
  [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7),
  [1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)</sup>
- Fixed Moyai connect codes being signed outside the FIPS provider in the FIPS image (#56918)
- Fixed session affinity and `prompt_cache_alerts` failing on the FIPS image (#57098, #57099, #57692)
- Fixed AWS SigV4 signing running outside the FIPS module when `fips_mode` is on (#57376, #57378)
- Fixed the daily team spend key widened in v1.114.0-dev.2, which now returns to seven columns on its own after upgrade
  (#57678)
- Changed Rust gateway to refuse spend log retention settings when running standalone (#55375)
- Changed startup to fail when the Rust database pool cannot connect, instead of serving 503 on key requests (#56427)
  <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7),
  [1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)</sup>
- Changed the `proxy` extra to install `meteorjson` in place of `orjson` (#57948)
- Changed FIPS image session and MCP state tokens to the FIPS provider, so users sign in again after upgrading (#58189)
- Changed `fips_mode` to turn on with the FIPS image itself instead of a setting (#58285)
- Improved proxy startup by precompiling Python bytecode in the Docker image (#57614)

</details>

<details><summary><b>SDK</b> (5)</summary>

- Added support for `litellm.search()` to call a search tool registered on a LiteLLM proxy (#55286)
- Fixed `completion()` with `fallbacks` or `model_list` failing with `requested_tool_choice` 400 or returning `None`,
  broken since v1.111.0-rc.1 (#55227)
- Fixed `No module named 'orjson'` in SDK Messages streaming with `include_cost_in_streaming_usage` on (#55405)
- Fixed `from litellm.router import Router` importing `litellm.proxy` (#56188)
- Removed forced log-level suppression of `httpx` and `APScheduler` loggers on import (#28078)

</details>

<details><summary><b>Performance</b> (16)</summary>

- Fixed worker health check stalls on broken long streams when token counting is disabled (#56224)
- Fixed proxy pods exhausting Postgres connections by draining spend deliveries all at once, broken since v1.111.0
  (#56511)
- Fixed memory growth from legacy loggers collecting a finalizer on every request (#58121)
- Improved agent client JWT checks with a short negative cache for unbound clients (#53451)
- Improved spend delivery retries with an index for due retries and separate claim lanes (#54530)
- Improved Usage user reports to read spend in smaller batches so long ranges can finish (#55010)
- Improved `import litellm` time by cutting garbage collection passes during import (#55108)
- Improved `import litellm` time by loading fine-tuning handlers on first use (#55210)
- Improved `import litellm` time by loading the Anthropic `/v1/messages` code on first use (#55270, #55372)
- Improved the gateway to serve `store_prompts_in_spend_logs: false` natively instead of sending requests to Python
  (#55437)
- Improved the gateway to accept the `return_response_headers` setting without sending requests to Python (#55439)
- Improved `import litellm` time by loading the Router only on first use (#55537)
- Improved latency on long prompts by computing prefix block hashes in background spend logging (#55543)
- Improved `import litellm` time by loading the Files API handlers on first use (#55611)
- Improved saves of `model_batch_enqueued_token_limit` by skipping a full table read when no pooled allocation rises
  (#56032)
- Improved retried spend delivery on busy teams by splitting batches and not counting lock timeouts as attempts (#56232)

</details>

<details><summary><b>Other</b> (12)</summary>

- Added a global setting to return the upstream model name instead of the alias in responses (#50150)
- Added `*` for `enabled_providers` in web search interception and made an empty list default to Bedrock (#55590)
- Fixed `Bad file descriptor` 500 `Connection error` on healthy requests under timeout load by requiring uvloop 0.23.0
  (#54887)
- Fixed 503 `no_db_connection` being returned for errors that are not database failures, broken since v1.104.0 (#55238)
- Fixed repeated or missing deployments in paginated `/v2/model/info` across workers and added `sortBy=id` (#55307)
- Fixed 500 on multipart image uploads to `/v1/systemone` (#55352)
- Fixed blank error reasons on price map and beta headers reload, schedule, cancel and status endpoints (#56111)
- Fixed decisions responses returning the backend model name instead of the requested model (#56153)
- Fixed budget alerts being resent by recording delivery and reusing the email `Message-ID` on retries (#56341)
- Fixed `Retry-After` and other HTTPException headers being dropped from OpenAI-shaped errors (#56395)
- Fixed `allowed_domains` and `blocked_domains` being ignored on intercepted `web_search` (#56533)
- Changed the blocked URL error message to name the allowlist setting that takes precedence (#57253) <sup>Also in
  [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)</sup>

</details>

---

Backport #57124 · Backport #57314 · Backport #57315 · Backport #57335 · Backport #57495 · Backport #57546 · Backport
#57774 · Backport #57839 · Backport #57855 · Backport #57965 · Backport #57980 · Backport #58194 · Backport #58371 ·
Backport #58442 · Backport #58460 · Backport #58637 · Backport #58767 · Backport #58928 · Backport #59016 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.0-rc.2...v1.114.0)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.5
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.113.5

13 PRs. 1 added, 3 fixed, 3 changed. 1 needs action

### Action required

- **Cost tracking and pricing:** Set `use_spend_logs_ledger: true` to keep every request on the SpendLogs ledger
  (#58604) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>

### Changes

- **Caching:** Fixed Azure Redis with AKS Workload Identity and a client ID, so every worker sees the same cached keys
  (#58394) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>
- **Routing and fallbacks:** Added `silent_model` mirroring for `/v1/messages` and `/v1/responses`, not only
  `/v1/chat/completions` (#57357)
- **Routing and fallbacks:** Fixed `silent_model` mirrors dropping the primary deployment's `store: false` (#58119)
- **Cost tracking and pricing:** Changed spend tracking back to the spend queues for Python-served requests, unless
  `use_spend_logs_ledger: true` (#58604) <sup>Also in
  [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>
- **Keys, teams and auth:** Fixed 401 on new virtual keys and startup failures behind transaction poolers like
  PgBouncer, broken since v1.112.0 (#56466, #58069) <sup>Also in
  [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>
- **Deployment:** Changed the proxy to refuse to start when its Rust database pool cannot connect, instead of failing
  every virtual key (#56427) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>
- **Deployment:** Changed the database pool to give up on a silent connect after 5s, set `database_connect_timeout: 0`
  for the old wait (#56443) <sup>Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)</sup>

---

Backport #57777 · Backport #58459 · Backport #58605 · Backport #58635 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.4...v1.113.5)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.4
```

Same command for `docker.io/litellm/litellm`

## What's new in 1.113.4

6 PRs. 2 changed, 1 improved. No action needed to upgrade

### Changes

- **Cost tracking and pricing:** Changed spend ledger delivery to run on one pod at once, and
  `LITELLM_ACCOUNTING_DELIVERY_ENABLED=false` opts out a pod (#58028, #58244)
- **Deployment:** Changed `fips_mode` to follow the build, so the FIPS image always runs it and the `fips_mode` settings
  are ignored (#58287)
- **Deployment:** Improved the FIPS image so session and MCP state tokens are sealed inside the FIPS module (#58189)

---

Backport #58252 · Backport #58374 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.3...v1.113.4)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.3
```

Same command for `docker.io/litellm/litellm`

## What's new in 1.113.3

23 PRs. 1 added, 4 fixed, 2 changed, 3 improved. 3 need action

### Action required

- **Deployment:** Upgrade pip installs with `pip install 'litellm[proxy]==1.113.3'` so `meteorjson` installs, or the
  proxy fails to start (#57958)
- **AWS Bedrock:** Grant the IAM role `bedrock-websearch:InvokeSearch`, or clients that send `web_search` by default,
  such as Codex, get a 403 from Bedrock (#58019)
- **Cost tracking and pricing:** With `use_spend_logs_ledger: false`, spend already queued in the ledger is no longer
  applied to totals until you turn it back on (#58203) <sup>Also in
  [1.112.5](https://github.com/BerriAI/litellm/releases/tag/v1.112.5)</sup>

### Changes

- **AWS Bedrock:** Fixed the Bedrock Runtime Responses API dropping the `web_search` tool for OpenAI GPT models (#58019)
- **Messages API:** Fixed `/v1/messages` streams billing only output tokens when the final usage sends input and cache
  counts as null or 0, broken since v1.113.0 (#57279)
- **MCP:** Improved `tools/list` speed, which added up to about a second per listing with many servers and tools
  (#56880) <sup>Also in [1.112.4](https://github.com/BerriAI/litellm/releases/tag/v1.112.4)</sup>
- **Cost tracking and pricing:** Fixed key, team and user spend falling behind when a large backlog of spend deliveries
  waits on retry, broken since v1.111.0 (#54530, #55601, #56057, #56232) <sup>Also in
  [1.112.5](https://github.com/BerriAI/litellm/releases/tag/v1.112.5)</sup>
- **Cost tracking and pricing:** Changed `use_spend_logs_ledger: false` to also stop the delivery drain, retry scan and
  cleanup (#58203) <sup>Also in [1.112.5](https://github.com/BerriAI/litellm/releases/tag/v1.112.5)</sup>
- **Deployment:** Added `LITELLM_FIPS_MODE` to turn on `fips_mode` before the config loads, and botocore now signs in
  the FIPS provider (#57378)
- **Deployment:** Fixed session affinity and `prompt_cache_alerts` failing on the FIPS image (#57098, #57099, #57692)
- **Deployment:** Changed the `proxy` extra to install `meteorjson` in place of `orjson` (#57958)
- **Deployment:** Improved `fips_mode` so JWT, AWS SigV4, Redis TLS key and MCP token crypto run inside the FIPS module
  (#50875, #54422, #54429, #55972, #56918, #57376, #57979)
- **Performance:** Improved FIPS image cold starts by shipping precompiled Python bytecode (#58217)

---

Backport #57550 · Backport #57984 · Backport #58177 · Backport #58193 · Backport #58215 · Backport #58216 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.2...v1.113.3)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.2
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.113.2

2 PRs. 1 fixed. No action needed to upgrade

### Changes

- **Other providers:** Fixed Fireworks router spend logs: they now show the served model, not `auto`, and the cost
  Fireworks reports (#57642)

---

Backport #57861 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.1...v1.113.2)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.1
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.113.1

7 PRs. 4 fixed, 1 changed, 1 improved. No action needed to upgrade

### Changes

- **AWS Bedrock:** Fixed `/v1/messages` failing for up to a minute when container credentials are close to expiry,
  broken since v1.111.0 (#56283)
- **Cost tracking and pricing:** Fixed `/v1/messages` retries and fallbacks being billed at the price of the wrong
  deployment, broken since v1.113.0 (#57490)
- **Logging and observability:** Fixed OTel v2 exporting no server span when the proxy runs under `ddtrace-run`, broken
  since v1.108.0 (#54016)
- **Keys, teams and auth:** Fixed 403 on every delegated managed agent call when role-based access control is on
  (#57293)
- **Performance:** Improved Docker image startup by shipping precompiled Python bytecode (#57613)
- **Other:** Changed the blocked URL message to name the `user_url_allowed_hosts` setting that takes precedence (#57253)

---

Backport #57316 · Backport #57334 · Backport #57496 · Backport #57547 · Backport #57592 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.113.0...v1.113.1)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.113.0
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.113.0

682 PRs. 78 added, 230 fixed, 24 changed, 20 improved, 2 removed. 5 need action

### Action required

- **Messages API:** Remove `container`, `top_k` and `inference_geo` from `/v1/messages` requests that route to OpenAI
  models (#54173)
- **Keys, teams and auth:** Add `/watsonx` and `/langfuse` to `allowed_passthrough_routes` for non-admin keys that use
  them (#55007)
- **Guardrails:** Point custom guardrail paths at a class, not an instance (#50838)
- **Other:** Move calls from `/typesafe/...` to `/v1/systemone` or `/v1/decisions` (#52165)
- **Vertex AI and Gemini:** Set `GEMINI_API_BASE` on the proxy instead of sending `api_base` per request on
  `/v1beta/agents` (#56319)

### Highlights

- **Deployment:** Fixed proxy with a database crashing at startup on Python 3.10 and prisma 0.13+, broken since v1.111.0
  (#54416)
- **Deployment:** Fixed dropped requests on pooled keep-alive connections when workers recycle, broken since v1.107.0
  (#53882, #53908)
- **Keys, teams and auth:** Added per-key and per-team model input and output token limits (ITPM/OTPM) to the v3 rate
  limiter (#54311)
- **Keys, teams and auth:** Added LDAP group sync to team memberships, with LDAP authoritative for matched teams when
  writes are on (#50130)
- **Caching:** Added semantic cache on/off, similarity threshold and TTL overrides per key, user and team (#53905)
- **Caching:** Fixed Redis connection count climbing every 10 minutes by reusing the async pool (#34871)
- **Guardrails:** Fixed Presidio not masking PII in streamed and non-streamed tool calls (#53396)
- **Logging and observability:** Fixed missing Prometheus histograms and metrics with `PROMETHEUS_MULTIPROC_DIR` or a
  separate metrics port, broken since v1.110.0 (#54393)
- **Lens:** Added an authenticated SDK callback that sends traces to Lens without manual OTLP setup (#55012)
- **Other providers:** Added Huawei Cloud MaaS provider with cost map pricing (#54225)

### All changes

<details><summary><b>OpenAI</b> (10)</summary>

- Added the four OpenAI Healthcare model configurations with pricing so spend is tracked (#54199)
- Fixed `max_tokens` 400 and Claude Code failures on `gpt-chat-latest` and `chat-latest` models (#51151)
- Fixed Agents API session calls through `/openai` logging $0 spend, so budgets now apply (#51237)
- Fixed `background: true` pass-through responses logging $0 instead of billing the creating key (#53586)
- Fixed 400 on GPT Image 2.5 `image_edit` when sending a `markup` file (#53815)
- Fixed `drop_params` not applying to reasoning objects on `openai/` chat, Responses and `/v1/messages` (#53865)
- Fixed o3 `reasoning_effort` of minimal or none, now dropped with `drop_params` or refused clearly (#54066)
- Fixed `chat-latest` max input tokens, now 272000 instead of 400000 (#54260)
- Fixed image edits failing when they name a LiteLLM file id, by sending the deployment's OpenAI file id (#54274)
- Fixed OpenAI pass-through calls ignoring a deployment's custom `model_info` prices in spend and budgets (#54551)

</details>

<details><summary><b>Azure</b> (9)</summary>

- Fixed streamed Azure chats dropping `prompt_filter_results` and finish-chunk `content_filter_results` (#50932)
- Fixed pass-through to a new Azure AI Search index failing with a 500 until each instance syncs (#51098)
- Fixed async Azure transcriptions ignoring the deployment's `api_version` (#53400)
- Fixed `/azure/...` passthrough returning 500 when the model matches a non-Azure group, broken since v1.109.1 (#53904)
- Fixed `azure_ai/kimi-k3.1-pro` limits to 1,000,000 input and 262,144 output tokens (#54057)
- Fixed deprecation dates of four Azure gpt-chat-latest models to match the retirement schedule (#54555)
- Fixed excessive memory use in Azure Document Intelligence output when page spans overlap (#54568)
- Fixed client `anthropic-beta` header being dropped for `azure_ai` deployments on `/v1/messages` (#55113)
- Changed five `azure_ai` model retirement dates to the later dates Azure states (#54067, #54184)

</details>

<details><summary><b>Anthropic</b> (10)</summary>

- Added a January 22, 2027 retirement date for `claude-opus-4-5` in the cost map (#53883)
- Fixed 400 from Claude on `/v1/messages` when mixed Claude and Gemini groups send unsigned thinking blocks (#51793)
- Fixed safeguards classifier and compaction summary calls logging under a random session id (#53405)
- Fixed 500 on a malformed `thinking_blocks`, which now answers 400 naming the field (#53762)
- Fixed 1 phantom output token logged when an error frame follows `message_start`, now logs 0 (#53914)
- Fixed Anthropic cache tokens missing from the response token total used by usage-based routing (#53999)
- Fixed async automatic `cache_control` insertion crashing on Pydantic `Message` inputs, broken since v1.112.0-dev.1
  (#54055) <sup>Also in [1.112.0](https://github.com/BerriAI/litellm/releases/tag/v1.112.0)</sup>
- Fixed 500 when a list or object advisor block id appears in message history (#54167)
- Fixed inherited Anthropic keys replacing configured bearer credentials on Anthropic fallbacks (#54271)
- Fixed rate-limit gauges not updating for streamed `/v1/messages`, `/anthropic` pass-through and Foundry Claude
  (#54373)

</details>

<details><summary><b>AWS Bedrock</b> (16)</summary>

- Added the May 23, 2027 end of life date for Claude Opus 4.5 models (#53933)
- Added Bedrock GovCloud `us-gov.openai.gpt-5.6-cyber` pricing at its model card price (#54277)
- Added native pricing and serving of Claude on the `bedrock_mantle` provider on the Rust gateway (#54946)
- Fixed Bedrock model discovery ignoring the configured control-plane endpoint (#50840)
- Fixed a one minute worker stall on small Bedrock tools with shared `$defs` (#51137)
- Fixed failures on Bedrock deployments with an empty `api_base` or runtime endpoint (#51244)
- Fixed 400 on computer and browser toolsets with Bedrock invoke `/v1/messages` (#51756)
- Fixed expired AWS SSO logins or missing profiles returning 500 instead of 401 (#53362)
- Fixed 400 on `encoding_format` for OpenAI SDK embeddings on Bedrock Nova 2 (#53755)
- Fixed Bedrock pass-through `UnknownOperationException` for `bedrock/invoke/<id>` and `bedrock/converse/<id>` models
  (#53836)
- Fixed `/v1/messages` 400 for the `server-side-fallback` beta on Bedrock Invoke, Mantle and Databricks (#53857)
- Fixed forwarded Anthropic keys replacing IAM auth on Bedrock fallbacks (#54209)
- Fixed 400 on Mantle gemma-4 tool schemas that include `propertyNames` (#54214)
- Fixed pass-through Bedrock Mantle Messages calls logging $0 or billing at Anthropic rates (#54236)
- Fixed Nova audio and video embeddings billing $0 on deployments that set only a token price, broken since v1.112.0
  (#54304)
- Fixed 400 from Bedrock Invoke when Claude Code adds tools mid-conversation with `inline-tools-2026-09-15` (#55032)

</details>

<details><summary><b>Vertex AI and Gemini</b> (19)</summary>

- Added Gemini page and sheet slice options and Files API references on chat completions (#52611)
- Added cost tracking for `vertex_ai/gemini-4-neon-cyber-permissive` (#53896)
- Added Flex image output token prices for four Vertex Gemini image models (#54718)
- Fixed Gemini image refusals returning 200 with `data: []`, they now return an error (#29125)
- Fixed Gemini TTS returning WAV for `format: pcm16` and a doubled header on `/v1/audio/speech` (#51145)
- Fixed 400 from newer Gemini models when the last user message is empty (#51311)
- Fixed Vertex Imagen image edit returning `ValueError` instead of a 400 `BadRequestError` on missing image or prompt
  (#52538)
- Fixed Gemini image `size` and `imageConfig` being ignored, unmappable values now return 400 (#53580)
- Fixed Gemini batch lines that end malformed with no output being reported as successful (#53957)
- Fixed Gemini embedding `video_metadata` that samples no frames, which now answers 400 instead of 500 (#54086)
- Fixed Gemini Chat Completions rejecting `tool_choice` value `validated` (#54191)
- Fixed 400 for `wav` as `audio.format` on Gemini TTS chat completions (#54289)
- Fixed `gemini/gemini-2.5-flash-image` Flex image output tokens billed at the standard rate (#54331)
- Fixed `cache_control` on a later turn caching only that turn, which gave Gemini 400s or wrong answers, broken since
  v1.105.0 (#54434)
- Fixed missing success logging and spend for `streamGenerateContent` calls when the client disconnects early (#54545)
- Fixed `/v1/messages` with `cache_control` failing with a 400 on Gemini 4 models (#54999) <sup>Also in
  [1.108.22](https://github.com/BerriAI/litellm/releases/tag/v1.108.22)</sup>
- Changed `GET /v1beta/files` on `/gemini` to list only files the calling key owns, admins still see all (#54308)
- Changed `/v1beta/agents` to answer 400 when a request sets the Gemini endpoint in `litellm_params_template` (#56319)
- Improved memory use of concurrent Vertex image edits by streaming request bodies (#53877)

</details>

<details><summary><b>Other providers</b> (32)</summary>

- Added MiniMax-H3-Image support on `/v1/images/generations` and `/v1/images/edits` with spend tracking (#50881)
- Added Nace `nace/parse-*` document parsing as an OCR provider on `/v1/ocr` with spend tracking (#52519)
- Added cost tracking for `together_ai/deepseek-ai/DeepSeek-V4.1-Flash-1017-fast` (#53906)
- Added a December 11, 2026 retirement date for `databricks/databricks-gpt-5-nano` (#53907)
- Added fal.ai `fal_ai/recraft/vectorize/pro` and FLUX 3 Max video promotional pricing through December 7 (#53974)
- Added function tool support for 19 more Perplexity Agent API models, and new ones get tools by default (#54047)
- Added Volcengine Ark Seedream image generation, editing and pricing (#54076)
- Added Huawei Cloud MaaS provider with cost map pricing (#54225)
- Added Fireworks Qwen4 Max and Hy4 Flash serverless pricing so requests no longer track at $0 (#54237)
- Added pricing for Fal Krea 3 LoRA text-to-image and edit models (#54380)
- Added pricing for xAI `grok-4.6-latest` and `grok-4.7-latest` and `xai/grok-4.6` batch prices (#54381)
- Added Fireworks Inkling 2 Small pricing so its requests no longer track at $0 (#54499)
- Added Fireworks GLM 5.3 Flex, GLM 5.3 Flash Flex and GLM 5.3 Spot pricing (#54560)
- Added Databricks Gemini Nano Banana 2.1, Gemini 4 Neon and Kimi K3.1 Pro Fast to the model cost map (#54745)
- Added retirement dates for xAI `grok-code-fast` and `grok-code-fast-1-0825` in the cost map (#54764)
- Fixed OpenRouter streams dropping chunks that carry only `reasoning_details`, such as Claude's thinking signature
  (#48412)
- Fixed streamed vLLM chat dropping `prompt_token_ids` and spend rows storing prompt text with message logging off
  (#51087)
- Fixed DeepSeek V4 on `/v1/messages` ignoring `output_config.effort` and `thinking` (#51317)
- Fixed GitHub Copilot `invalid_pdf_request` errors when messages include HTML or plain-text documents (#53554)
- Fixed Ollama model info lookups ignoring the call's `api_base` and `api_key`, and added retries (#53830)
- Fixed Perplexity agent models rejecting or dropping function tools on chat completions (#53952)
- Fixed Mistral rejecting unknown message fields when `drop_params` is on (#53962, #54040)
- Fixed 400 on `logprobs` and `top_logprobs` for `nvidia_nim/` chat calls (#54008)
- Fixed null context window and output limits for OpenRouter models, now read from OpenRouter's catalog (#54046)
- Fixed streamed watsonx chat calls reporting estimated token counts instead of the provider's usage (#54052)
- Fixed Fireworks `hy4-flash` max input tokens, now 524288 instead of 262144 (#54265)
- Fixed 400 on `reasoning_effort` and `/v1/messages` thinking for `zai/glm-5.3` (#54279)
- Fixed GitHub Copilot requests failing for ghe.com shared logins, broken since v1.110.0 (#54366)
- Fixed Baseten DeepSeek-V4.1-Flash-Fast listed as supporting response schema in the cost map (#54669)
- Fixed DashScope rerank reporting $0 cost despite a configured rate (#54801)
- Changed Together AI `together_ai/Qwen/Qwen4-Max` pricing to the regular rate now that the promotion ended (#53973)
- Changed the deprecation date of four Together AI models to 2026-12-09 (#54558)

</details>

<details><summary><b>Chat completions</b> (9)</summary>

- Fixed relaying of upstream error `param`, `type` and `code` from OpenAI-compatible backends (#51809)
- Fixed `access_programs` and prompt cache fields missing from chat completions on OpenAI SDK 3 (#51814)
- Fixed hosted vLLM and Azure rewriting the caller's own `messages` parts in place (#51841)
- Fixed streamed chat chunks omitting `finish_reason: null` before the last chunk, which the Mistral SDK rejected
  (#53876)
- Fixed gateway chat usage dropping fields the Python proxy reports (#54166)
- Fixed 400 on mid-conversation system messages for system-first Qwen deployments (#54347)
- Fixed mid-stream upstream aborts showing as a clean `stop` on `azure_ai`, `databricks` and Vertex Model Garden
  (#54443)
- Fixed refusal text going missing in chat streams bridged through the Responses API (#54496)
- Fixed async streams erroring when the connection drops right after the finish on Vertex Mistral, Jamba and watsonx
  (#54565)

</details>

<details><summary><b>Responses API</b> (13)</summary>

- Fixed forked `/v1/responses` sessions replaying every turn instead of only their ancestors (#49519)
- Fixed 429s on TPM-limited keys after a Responses WebSocket closes, broken since v1.107.0 (#51086)
- Fixed shortened tool names resolving inconsistently in replies, tool permissions and spend logs on `/v1/responses`
  (#53269)
- Fixed failures on long tool call IDs when Responses requests are bridged to chat completions (#53390)
- Fixed Responses WebSocket turns skipping the deployment `itpm` limit that HTTP requests hit (#53594)
- Fixed `invalid_encrypted_content` 400 on fallback after faked `/v1/responses` streams (#53746)
- Fixed `max_parallel_requests` slot staying held when a Responses WebSocket is refused at open (#53902)
- Fixed streamed tool call arguments arriving as JSON objects instead of strings on Responses (#53953)
- Fixed `background_options` on `/v1/responses` being dropped before reaching OpenAI (#53991)
- Fixed 400 and 500 errors on replayed tool names over 64 characters and guardrail edits with shared MCP labels (#54240)
- Fixed spend for cancelled native `/v1/responses` streams to use the usage the provider reports (#54752)
- Fixed cancelling or deleting a background response leaving its provider stream running (#54789)
- Changed unknown `previous_response_id` on chat-bridged `/v1/responses` to return 400 (#53766)

</details>

<details><summary><b>Messages API</b> (17)</summary>

- Added per-deployment `deferred_tools` handling on `/v1/messages` to keep prompt cache on non-Anthropic models (#54183)
- Added configured model descriptions to Anthropic-format model lists (#54282)
- Added `usage.cost` on `/v1/messages` stream `message_delta` events in the Rust gateway (#55155)
- Fixed `/v1/messages` to OpenAI ignoring `thinking: disabled`, `display`, `between_tools` and `output_config.effort`
  (#49765)
- Fixed `/v1/messages` ignoring `output_config.effort` beside a thinking budget on non-Claude models (#49846)
- Fixed empty answers when a web search turn reaches `max_agentic_loops` and dropped `max_tokens` on follow-ups (#54053)
- Fixed `/v1/messages` null user or system text blocks, which now answer 400 like Anthropic (#54165)
- Fixed blocked streamed `/v1/messages` calls logging as success with 0 output tokens and $0 spend (#54238)
- Fixed `message_start` on `/v1/messages` being held until the first content delta when retries are on, broken since
  v1.106.0 (#54319)
- Fixed Claude Code on vLLM stopping after one tool call because `tool_use` ids were rewritten, broken since v1.91.0
  (#54468)
- Fixed missing `x-litellm-key-max-budget` header on answers served by the Rust gateway (#54617)
- Fixed end users named in `metadata.user_id` skipping budget and model checks on the Rust gateway (#54818)
- Fixed missing `x-litellm-response-cost` header on `/v1/messages` answers served by the Rust gateway (#54963)
- Changed `/v1/messages` with `enable_pre_call_checks` to stay native, and the 400 no longer lists token counts (#53039)
- Changed `/v1/messages` to OpenAI models to reject `container`, `top_k` and `inference_geo` with 400 (#54173)
- Changed `/v1/messages` to log `reasoning_tokens` as 0 when thinking has no reported token count (#54954)
- Improved Rust gateway to forward `safeguards` to the provider natively, as sent by Claude Code auto mode (#55110)

</details>

<details><summary><b>Realtime</b> (3)</summary>

- Added `elevenlabs/scribe_v2_realtime` realtime transcription on `/v1/realtime` with spend tracking (#48984)
- Added Gnani Prisma v2.5 and v3.0 realtime transcription (#53828)
- Fixed TPM limits being ignored during `/v1/realtime` sessions for keys, teams, tags, agents and projects (#53689)

</details>

<details><summary><b>Embeddings, images and audio</b> (6)</summary>

- Fixed text-to-speech ignoring the provider's own API key variable (#39522)
- Fixed `text`, `srt` and `vtt` transcriptions returning JSON instead of plain text (#53255)
- Fixed 400 and 500 errors on JSON-form image edits with image links sent to OpenAI and Azure (#53864)
- Fixed 500 on image generation and edit with `stream=true` (#53966)
- Fixed TPM limits charging nothing for embeddings the provider reports as 0 tokens (#54088)
- Fixed embedding `extra_body` fields landing at the wrong path for Vertex, Gemini and SageMaker Cohere (#54273)

</details>

<details><summary><b>Batches and files</b> (4)</summary>

- Fixed Bedrock batch retrieve and cancel always reporting `/v1/chat/completions` as the endpoint (#50784)
- Fixed files uploaded for several `litellm_proxy/*` targets failing with 400 on all but one target (#54181)
- Changed timed-out file and batch creates to no longer be resent to the provider (#51315)
- Changed plain provider file uploads and listings to cover only the uploading team's files (#53084)

</details>

<details><summary><b>Vector stores</b> (1)</summary>

- Fixed provider 400 errors caused by vector store ids sent in request bodies (#51209)

</details>

<details><summary><b>Token counting</b> (3)</summary>

- Fixed 500 on `/utils/token_counter` for a contents-only body, and unreadable `contents` now returns 400 (#50710)
- Fixed 500 from `/utils/token_counter` on unreadable content blocks, now 400 naming the block (#53829)
- Fixed 400 on `/utils/token_counter` and `/v1/messages/count_tokens` for histories with a fallback block (#54006)

</details>

<details><summary><b>MCP</b> (26)</summary>

- Added proxy log entries for OAuth errors at `/token`, `/register` and `/authorize` (#52401)
- Added separate cached OAuth tokens for named MCP credentials that share an OAuth app (#53506)
- Added saving per-server `events` settings on MCP servers, kept across server edits (#53602)
- Added validation that rejects named MCP credentials differing only by case within one server (#53621)
- Added keeping the saved secret of a named MCP credential when it is edited (#53634)
- Added MCP server OAuth settings to the Terraform `litellm_mcp_server` resource (#53862)
- Added `mcp_info.resource_uri_match: path_only` option for routing aggregate `resources/read` calls (#54486)
- Added Granola and Attio to the MCP catalog and preselected OAuth for hosted OAuth servers (#54490)
- Fixed tool display name and description overrides being dropped for `config.yaml` MCP servers (#52380)
- Fixed `require_key_mcp_access_defined` being ignored when saved in the database (#52414)
- Fixed named MCP credentials staying encrypted with the old key after master key rotation (#53671)
- Fixed a forced hosted MCP `tool_choice` still reaching the provider under `drop_params` (#53697)
- Fixed `GET /authorize` deleting the dashboard cookie of a `PROXY_ADMIN_ID` admin (#53844)
- Fixed YAML-only MCP gateways reloading the catalog on every request, broken since v1.106.0 (#53989)
- Fixed chat rejecting an MCP server that the dashboard viewer's team was granted (#54316)
- Fixed MCP tool calls releasing the request's slot and budget holds early and adding extra TPM tokens to the key
  (#54469)
- Fixed a dashboard session's `Authorization` reaching MCP guardrails and `extra_headers` servers on chat and responses
  (#54587)
- Fixed MCP OAuth sessions dropping when several replicas refresh the same user token at once (#54808, #54814)
- Fixed MCP OAuth refresh outages and bad client secrets prompting sign-in or looping on 500 and 503 (#54810)
- Fixed dead MCP OAuth grants showing as connected, and a failed refresh or disconnect wiping a newer sign-in (#54812,
  #54816)
- Fixed managed MCP OAuth reauthentication returning a 200 tool error instead of a sign-in challenge (#54815)
- Fixed MCP catalog pagination failing when the client IP changes between pages (#55121)
- Fixed MCP OAuth authorization dropping the `offline_access` refresh scope, broken since v1.107.0 (#55123)
- Improved scheduled MCP reloads by batching OAuth client reads for YAML servers (#54091)
- Improved aggregate `/mcp` resources/read by caching upstream owner discovery and bounding slow servers (#54487)
- Improved scheduled MCP refreshes by skipping catalog rebuilds when the database revision is unchanged (#54514)

</details>

<details><summary><b>Agents</b> (1)</summary>

- Fixed chat, `/v1/responses` and `/v1/messages` calls to per-query agents billing $0 (#51808)

</details>

<details><summary><b>Guardrails</b> (15)</summary>

- Fixed Bedrock `during_call` guardrail rescanning history instead of honoring `only_scan_new_messages` (#53258)
- Fixed tools-returning guardrails rewriting every `/v1/messages` tool and dropping `web_search` (#53290)
- Fixed the Guardrails Monitor detail page for a guardrail removed from config (#53315)
- Fixed Presidio not masking PII in streamed and non-streamed tool calls (#53396)
- Fixed Bedrock `during_call` guardrail skipping the system prompt and tool results on `/v1/messages` (#53507)
- Fixed denied tool calls reaching clients on unusual `/v1/messages` stream framings (#53673)
- Fixed `cache_control` being dropped on `/v1/messages` for Claude and Gemini alias model names (#53742)
- Fixed masked answers keeping vLLM token ids and logprobs that spell the original words (#53758)
- Fixed output guardrails skipping refusal text on chat and Responses, including streams and WebSocket frames (#54039)
- Fixed Bedrock guardrail tool call scans logging blocks as passed and skipping Gemini `generateContent` tool calls
  (#54169)
- Fixed content filters skipping `generateContent` turns with one-object `parts` and unchecked tool call args and
  results, broken since v1.109.0 (#54359)
- Fixed Presidio `logging_only` mode masking the client's response and buffering streams (#54502)
- Fixed generic guardrail `request_headers` including hop-by-hop headers such as `connection` (#55080)
- Changed startup to fail when a custom guardrail path names an instance, and `--validate_config` fails it (#50838)
- Improved Presidio streaming first-frame wait to cut CPU on streams with many leading frames (#54379)

</details>

<details><summary><b>Caching</b> (13)</summary>

- Added semantic cache on/off, similarity threshold and TTL overrides per key, user and team (#53905)
- Added key, user, team and global scoped `enabled` and `ttl` settings for exact-match response caching (#54041)
- Added a deployment setting to choose which `cache` controls a request may override (#54219)
- Fixed Redis connection count climbing every 10 minutes by reusing the async pool (#34871)
- Fixed cached responses being shared across requests with different `extra_body` (#53898)
- Fixed missing cache-key header on non-streaming `/v1/messages` cache hits (#54217)
- Fixed refreshed in-memory cached responses keeping their old expiry instead of the request TTL (#54270)
- Fixed sync embedding calls crashing on cache entries written by async batches (#54281)
- Fixed keys with cache settings choosing a cache namespace per request instead of using their own, broken since
  v1.111.0 (#54295)
- Fixed redis-semantic cache failing to build for restricted Redis users by upgrading `redisvl` to 0.26.0 (#54410)
- Fixed caching being wrongly enabled or disabled at the message limit on bridged chat requests (#54500)
- Fixed native Redis stores ignoring `cache_params.namespace`, so shared Redis limits and cooldowns collided, broken
  since v1.110.0 (#55138)
- Improved memory use of Redis cache logging by releasing caller frames without cyclic GC (#54105)

</details>

<details><summary><b>Routing and fallbacks</b> (8)</summary>

- Added an option to skip blocked deployments in background health checks (#52761)
- Added native serving of deployments that set `litellm_params.tags` on the Rust gateway, logged under those tags
  (#54941)
- Fixed local 400 on near-limit prompts and PDFs the provider accepts, by using each deployment's tokenizer (#49764)
- Fixed PDF token estimates rejecting requests that Gemini and OpenAI accept, broken since v1.106.0 (#54208)
- Fixed streamed responses not counting against a deployment's TPM with `enforce_model_rate_limits` (#54283)
- Fixed gateway retry after a context window refusal reusing the same Bedrock model under another spelling (#54791)
- Changed context window 400s to retry on another-model group deployment when `enable_pre_call_checks` is on (#54157)
- Improved `enforce_model_rate_limits` to stay in the gateway and return `retry-after` on refusals (#53061)

</details>

<details><summary><b>Cost tracking and pricing</b> (19)</summary>

- Added pricing for Fireworks Kimi K3.1 Pro Ultra-fast (#54627)
- Fixed `svg_usage` tokens not billed on `/v1/responses` `image_generation` calls with `output_format` svg (#53813)
- Fixed missing audio batch prices falling back to text pricing instead of half the audio rate (#53867)
- Fixed direct AI21 Jamba SDK calls returning no cost (#53868)
- Fixed rerank responses dropping provider usage and reported costs (#53893)
- Fixed broken stream spend missing from live budget counters when Redis stalls, broken since v1.112.0 (#54003)
- Fixed cost map reload not adding new models to `litellm.model_list` and `model_list_set` (#54058)
- Fixed Responses `image_generation` tool images ignoring deployment custom pricing (#54303)
- Fixed `no-log` requests not counting toward key and team spend with `use_spend_logs_ledger: false` (#54309)
- Fixed batch and failure costs ignoring a deployment's custom pricing when its id matches another provider's model
  (#54427)
- Fixed missing `metadata.cost_breakdown` in spend logs for image generation and edit calls (#54470)
- Fixed the lowercase `together_ai/thinkingmachines/inkling` cost map row keeping an old deprecation date (#54573)
- Fixed `azure_ai` deployments rerouted to `azure` and misbilled with a custom `LITELLM_MODEL_COST_MAP_URL` (#54771)
- Fixed `/v1/messages` streams cut short by the client or provider not being charged on the Rust gateway (#54989)
- Fixed spend delivery overloading a shared Postgres by sending at most two spend batches at a time across proxies,
  broken since v1.111.0 (#56622)
- Fixed `runwayml/kling_4` 4K clips billing at the expired 720p promo rate (#56985)
- Changed `/model/cost_map/source` and failed cost map reloads to omit the URL's query string and userinfo (#52804)
- Improved failed spend batch handling to avoid row lock waits and timeouts across pods (#53925)
- Improved Rust gateway serving of requests when `litellm_settings.cost_discount_config` is set (#55087)

</details>

<details><summary><b>Logging and observability</b> (26)</summary>

- Added a Mixpanel OpenTelemetry v2 preset callback (#49999)
- Added Prometheus metrics recording in the Rust gateway when `prometheus` is listed in `litellm_settings.callbacks`
  (#53712)
- Added Luca to the generic API compatible logging callbacks (#53899)
- Added retries for failed audit log writes and a metric counting entries that stay lost (#54417)
- Added an OTel setting to disable background service spans so jobs stop creating standalone traces (#54478)
- Added native `s3_v2` logging for calls served by the Rust gateway (#54535)
- Fixed requests answered by the gateway missing from the daily gateway request totals (#53704)
- Fixed spend logs storing `REDACTED_BY_LITELM` in guardrail fields and the logs page crashing on them (#53912)
- Fixed `langfuse` callback not uploading base64 images to media storage, bloating trace size, broken since
  v1.104.0-rc.1 (#53934)
- Fixed Langfuse logs of rejected requests copying the full prompt into model parameters (#54084)
- Fixed rejected `/v1/responses`, `/v1/completions` and `/v1/embeddings` requests logging a placeholder prompt (#54122)
- Fixed `None` custom metadata labels on Prometheus fallback metrics (#54197)
- Fixed missing Prometheus histograms and metrics with `PROMETHEUS_MULTIPROC_DIR` or a separate metrics port, broken
  since v1.110.0 (#54393)
- Fixed guardrail-matched prompt text staying in spend logs for no-log requests when the collector is on (#54479)
- Fixed `litellm_deployment_cooled_down` recording nothing when custom Prometheus labels are configured (#54488)
- Fixed false hanging-request alerts for completed requests and old entries hiding real hangs (#54493)
- Fixed budget alerts raising `ValueError` and never reaching Slack or MS Teams when no receiver email is set (#54505)
- Fixed `disable_spend_logs` being ignored when set from the Admin UI or database, or on Redis replay (#54526)
- Fixed `dropped_attributes` reading 0 on Langfuse OTel calls exported as a named trace's root (#54599)
- Fixed user agent tags missing from spend logs of calls served by the Rust gateway (#54940)
- Fixed `client_ip` and `user_agent` labels showing `None` on proxy request metrics for `/v1/messages` failures (#55070)
- Fixed logged `response.model` for streams being cut at the model's first slash or losing a Bedrock ARN prefix (#55086)
- Changed `/v1/messages` and `/anthropic` logs to use a size placeholder for base64 sources (#54161)
- Changed `langfuse_otel` to group calls sharing a `metadata.trace_id` into one Langfuse trace (#54408)
- Changed OTel to group background job service spans into one trace per run by default (#54513)
- Changed spend logs and daily usage to skip requests that fail authentication (#54608)

</details>

<details><summary><b>Keys, teams and auth</b> (25)</summary>

- Added LDAP group sync to team memberships, with LDAP authoritative for matched teams when writes are on (#50130)
- Added safe default routes for AI API service account keys, including reading their own spend and key info (#54027)
- Added fleet-wide team budgets set once from the control plane across dataplanes (#54056)
- Added OAuth client credentials for inference providers that reject static API keys (#54101)
- Added counting of cached input tokens against a team's per-model TPM limit (#54298)
- Added per-key and per-team model input and output token limits (ITPM/OTPM) to the v3 rate limiter (#54311)
- Added opt-in response headers showing remaining customer, org and member budgets per window (#54483)
- Added native JWT authentication on the Rust gateway, including team and user lookups (#54579, #54580, #54581, #54600,
  #54708, #54842, #54844, #54851, #54853, #54856, #54870)
- Fixed SCIM user writes overwriting teams a concurrent group push added (#50785)
- Fixed Claude Code gateway and `lite login` sign-in never completing when SSO is SAML (#51473)
- Fixed HTTP 500 on every call when key or team `metadata.logging` is sent as a JSON string (#51719)
- Fixed SCIM PATCH `remove` with no value or filter not clearing user groups or group members (#51784)
- Fixed `ExceededBudget` refusing customers under budget when requests hit a cold spend counter (#52806)
- Fixed unreadable team rows reporting 404 `Team doesn't exist in db`, now answering 503 (#52923) <sup>Also in
  [1.112.0](https://github.com/BerriAI/litellm/releases/tag/v1.112.0)</sup>
- Fixed non-admins being able to set `spend` when creating a key (#53596)
- Fixed admin `oidc/env/...` api_key references returning 401 on batch cancel, OCR, `/v1/messages` and more (#53678)
- Fixed a failed `/team/new` leaving behind a member budget, model alias or permission row (#53763)
- Fixed teams showing only one access group when two admins assign them at once (#53840)
- Fixed generic SSO login failing for emails on `.local`, `.test` and other special-use domains (#54026)
- Fixed temp budget increase on a team default member keeping a stale copy of the default `max_budget` (#54307)
- Fixed TPM limits overshooting for large `system` prompts on `/v1/messages` and `instructions` on `/v1/responses`
  (#54318)
- Fixed requests going past `tpm_limit` after relay calls charged tokens with no rate-limit window open (#54401)
- Fixed a `team_ids_jwt_field` JWT claim sent as text being read as no team (#54841)
- Fixed saving a blank Default Teams budget clearing team member budget caps (#54933)
- Changed `/watsonx` and `/langfuse` pass-through to require `allowed_passthrough_routes` for non-admin keys (#55007)

</details>

<details><summary><b>Admin UI</b> (10)</summary>

- Added Cost Optimization tabs and filters that persist in the URL (#41463)
- Added MCP Servers tabs, filters and open server state that persist in the URL (#41471)
- Added the Reco guardrail card and logo to the Guardrail Garden (#50745)
- Added PDF export to the Usage page export modal (#53951)
- Added Responses as a Mode option for Test Connect when adding a model (#55001)
- Fixed Chinese dashboard translating built-in prompts and role names, and filled 54 missing translations (#52994,
  #53254)
- Fixed page layouts, button placement and tab underlines shifting below the new page headers (#54097)
- Fixed internal users landing on Home when page visibility hides it (#54563)
- Fixed badge text, such as the Beta badge next to Lens, going blank when a menu row is highlighted (#54987)
- Removed the Beta badge from Customer Management in the workspace switcher (#54510)

</details>

<details><summary><b>Lens</b> (9)</summary>

- Added Lens tracing controls and a Lens tab on key and team pages (#53191)
- Added automatic model key provisioning for embedded Lens (#53900)
- Added virtual key alias and user email to Lens traces forwarded by the gateway (#54952)
- Added an authenticated SDK callback that sends traces to Lens without manual OTLP setup (#55012)
- Added Monitor, Improve and Workspace groups and an unread Findings badge to embedded Lens navigation (#55045)
- Fixed 401 on Lens routes for keys sent in `x-api-key`, `api-key` and other key headers (#53810)
- Fixed embedded Lens rejecting a working dashboard login or picking a different account (#54248)
- Fixed `GET /v1/traces/agents` always returning 400 `Invalid trace query` (#55016)
- Changed `/ui/lens/` to use the gateway sidebar and theme toggle (#53887)

</details>

<details><summary><b>Deployment</b> (30)</summary>

- Added spend log writes from the Rust gateway when a database is configured (#53710)
- Added native gateway serving when `general_settings.allowed_routes` is set (#53794)
- Added write-only Terraform variables for key and team logging callbacks (#53861)
- Added a linter script for proxy `config.yaml` files (#53863)
- Added KEDA ScaledObjects for backend and ui in the Helm chart (#53875)
- Added optional private ingress to the AWS and GCP Terraform modules (#54212)
- Added native gateway serving when `general_settings.allowed_ips` is set (#54387)
- Added gateway support for `user_api_key_cache_ttl` and `user_api_key_cache_max_size` (#54523)
- Added support for `general_settings.disable_budget_reservation` on the Rust gateway (#54615)
- Fixed upgrades blocking spend log writes while request-log indexes build (#49667)
- Fixed stale spend totals after partitioning and views blocking old spend logs table cleanup (#50828)
- Fixed standalone gateway 501 on `drop_params`, `reasoning_auto_summary` and `request_timeout`, and 500 on timeouts
  (#51236)
- Fixed `litellm_team` updates in Terraform wiping team logging callbacks (#51708)
- Fixed Terraform rejecting `responses`, `realtime` and other modes on `litellm_model` (#52374)
- Fixed Rust gateway spend log rows not grouping under the caller's session (#53748)
- Fixed spend log partition creation blocking `SpendLogs` inserts (#53858)
- Fixed Terraform AWS and GCP gateways not loading models added in the Admin UI (#53860)
- Fixed dropped requests on pooled keep-alive connections when workers recycle, broken since v1.107.0 (#53882, #53908)
- Fixed the partitioning runbook leaving new spend logs in the DEFAULT partition (#53894)
- Fixed proxy startup failures on Postgres databases with SQL_ASCII encoding (#53965)
- Fixed imported `litellm_model` Terraform resources losing their routing model on update (#54226)
- Fixed boots blocked by `P3009` after a migration is stopped at the deploy time limit (#54284)
- Fixed proxy with a database crashing at startup on Python 3.10 and prisma 0.13+, broken since v1.111.0 (#54416)
- Fixed the proxy and migration jobs crashing on startup on pods with a read-only root filesystem (#55719)
- Fixed 503 `no_db_connection` on keyed requests with `sslmode=verify-ca`, including after an IAM or Entra token
  refresh, broken since v1.112.0 (#56043, #56307) <sup>Also in
  [1.112.3](https://github.com/BerriAI/litellm/releases/tag/v1.112.3)</sup>
- Fixed every keyed request failing behind a self-managed PgBouncer that rejects the database startup parameters, broken
  since v1.112.0 (#56231)
- Changed the native gateway to load the remote cost map when `LITELLM_MODEL_COST_MAP_URL` is set (#53555)
- Changed the default uvicorn keep-alive to 95s so load balancers close idle connections first (#53879)
- Improved the log for an unreadable `litellm_settings.drop_params` to say which clients keep it on (#54083)
- Improved `lint_config` to check `model_info` and report the settings a model needs (#54290)

</details>

<details><summary><b>SDK</b> (1)</summary>

- Fixed `from litellm.router import Router` importing the proxy (#54251)

</details>

<details><summary><b>Performance</b> (9)</summary>

- Added native budget checks for budgeted keys on the Rust gateway, before rate limiters count the call (#54622, #54625)
- Improved `import litellm` startup by serving the bundled cost map and refreshing the remote one in the background
  (#52795)
- Improved chat request latency for teams with large rosters (#53909)
- Improved `import litellm` time by loading realtime and provider cost code on first use (#54344)
- Improved `import litellm` time by no longer parsing the bundled cost map at import (#54515)
- Improved Rust gateway to serve keys with a team, owner, project or organization natively (#54778, #54869, #54873,
  #54874, #54875, #54876, #54882, #54883)
- Improved Rust gateway to serve `/v1/messages` requests with `metadata.user_id` natively for unrestricted end users
  (#54826)
- Improved Rust gateway handling of Claude Code model ids like `<name>[1m]` instead of falling back to Python (#54974)
- Improved CPU and memory use when streaming `/v1/messages` responses through the Rust gateway (#55055, #55061, #55065)

</details>

<details><summary><b>Other</b> (10)</summary>

- Added `preserve_trace_context` to forward caller trace headers unchanged on pass-through routes (#53275)
- Added more `x-litellm-*` call detail response headers on the Rust gateway (#53998)
- Fixed 500 or duplicate search requests when an HTTP/2 connection receives a graceful GOAWAY, broken since v1.109.0
  (#51278)
- Fixed `litellm --test` failing with `ValueError: Invalid test value` and a 401 from `--health`, broken since v1.61.20
  (#53866)
- Fixed tool discovery writes stopping for every worker when the Redis transaction buffer is on (#53886)
- Fixed an unreachable OCR `document_url` or `image_url` returning a provider 500 instead of a 400 (#54215)
- Fixed redaction of credential-named fields in relayed `error.provider_specific_fields` (#54302)
- Changed `lite models list` to print models alphabetically, with `--no-sort` to keep proxy order (#51248)
- Changed the default API reference to Scalar and removed ReDoc (#53063)
- Removed the `/typesafe/...` pass-through route in favor of `/v1/systemone` and `/v1/decisions` (#52165)

</details>

---

Backport #55215 · Backport #55360 · Backport #55567 · Backport #55588 · Backport #55626 · Backport #55644 · Backport
#55932 · Backport #56306 · Backport #56308 · Backport #56891 · Backport #56934 · Backport #56979 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.112.0-rc.2...v1.113.0)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.112.3
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.112.3

5 PRs. 2 fixed. No action needed to upgrade

### Changes

- **Deployment:** Fixed 503 `no_db_connection` on keyed requests when the database URL uses `sslmode=verify-ca`, broken
  since v1.112.0 (#56043, #56307)
- **Deployment:** Fixed proxy fleets sharing one Postgres running out of connections while writing spend, broken since
  v1.111.0 (#56621)

---

Backport #56302 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.112.2...v1.112.3)

## 1.112.2.2

- The add-on version is now written `X.Y.Z.NN` instead of with a dash counter. This release continues the counter
  (`1.112.2-1` → `1.112.2.2`), so Home Assistant can order versions and its update entity switches on when an update is
  available. No functional change.

## 1.112.2-1

- **Security:** `env.litellm[].value` and `env.valkey[].value` are now `password` fields and are no longer returned in
  plain text by the Supervisor API.
- **Breaking:** the UI now masks all `env.litellm` and `env.valkey` values, including non-secret ones such as
  `LITELLM_LOG`. Stored values are unchanged, no migration needed; review them in YAML mode.

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.112.2
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.112.2

5 PRs. 2 fixed, 1 changed. 1 needs action

### Action required

- **Vertex AI and Gemini:** Set `GEMINI_API_BASE` on the proxy instead of sending `api_base` per request on
  `/v1beta/agents` (#56318)

### Changes

- **Vertex AI and Gemini:** Changed `/v1beta/agents` to answer 400 when a request sets the Gemini endpoint in
  `litellm_params_template` (#56318)
- **Keys, teams and auth:** Fixed key auth failing behind a self-managed PgBouncer that rejects the `extra_float_digits`
  startup parameter, broken since v1.112.0 (#56231)
- **Deployment:** Fixed startup crash on pods with a read-only root filesystem and no writable temp directory (#55719)

---

Backport #55838 · Backport #55931 · Backport #56305 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.112.1...v1.112.2)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.112.1
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.112.1

2 PRs. 1 fixed. No action needed to upgrade

### Changes

- **MCP:** Fixed MCP OAuth users getting stuck after concurrent token refreshes, provider outages or a dead refresh
  grant (#55730)

---

[Full changelog](https://github.com/BerriAI/litellm/compare/v1.112.0...v1.112.1)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.112.0
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.112.0

810 PRs. 121 added, 317 fixed, 60 changed, 12 improved, 2 removed. 12 need action

### Action required

- **Cost tracking and pricing:** Switch queries that use `ProviderName` or `PublisherName` to `ServiceProviderName`
  (#52105)
- **AWS Bedrock:** Move Bedrock use of `supports_prompt_cache_breakpoint` to `supports_bedrock_converse_cache_point`
  (#52180)
- **OpenAI:** Catch `litellm.PermissionDeniedError` for 403 errors instead of `litellm.APIError` (#52179)
- **Chat completions:** Remove `previous_response_id` from chat completions and Messages requests (#53038)
- **Logging and observability:** Pass the full key alias when filtering spend logs by `key_alias` (#47795)
- **Keys, teams and auth:** Update clients that filter spend logs by another user's `user_id` or key, which now get 403
  (#52449)
- **Other providers:** Set an explicit key on JSON-configured providers that relied on `OPENAI_API_KEY` (#50819)
- **Anthropic:** Have an admin opt in before sending client `fallbacks` in `extra_body` (#48373)
- **MCP:** Opt in to gateway DCR registration if your upstream rejects the client's redirect address (#53059)
- **Deployment:** Set `LITELLM_SALT_KEY` to at least 14 bytes before enabling `fips_mode` (#52099)
- **AWS Bedrock:** Raise budgets on keys that call `bedrock/mantle/` in GovCloud if they sit near their limit (#52864)
- **Realtime:** Check budgets for Realtime WebRTC callers, since those calls are now billed (#53282, #53548)

### Highlights

- **Deployment:** Added a `--control-plane` flag to serve the control plane API from the existing image (#49654, #49655,
  #49656, #49657, #49658, #49659, #49660, #49661, #49662, #51762)
- **Realtime:** Added Azure `gpt-live-1` sessions on `/v1/live/sessions` (#53238)
- **Keys, teams and auth:** Added carryover of unused budget into the next period with a cap (#53309)
- **Keys, teams and auth:** Added support for signed-in Cursor CLI subscriptions (#52205)
- **Routing and fallbacks:** Added opt-in priority queues for async non-streaming chat after upstream 429 or 529
  responses (#51892)
- **Logging and observability:** Added an OTel span for every failed retry and fallback attempt (#50310)
- **Admin UI:** Added app groups with shared budgets and usage in Customer Management (#53232)
- **Admin UI:** Fixed SSO login redirecting to `http://` behind TLS termination, broken since v1.108.0 (#52213)
- **Vertex AI and Gemini:** Added Meta Muse models on Vertex AI with native Responses routing (#50768)

### All changes

<details><summary><b>OpenAI</b> (16)</summary>

- Added pricing for `omni-moderation-csam-latest` (#52047)
- Added pricing for OpenAI `gpt-6.2-astra`, `gpt-6.2-sol` and `gpt-6.2-astra-law` (#52316)
- Added `gpt-live-1.1` to the cost map at the published per-minute rate (#52926)
- Fixed Decisions prompt cache fields `prompt_cache_key` and `prompt_cache_options` not reaching OpenAI (#51457)
- Fixed `gpt-4o-transcribe` audio input spend being underreported, now billed at $6.00 per 1M tokens (#52303)
- Fixed `gpt-4o-mini-tts` speech cost missing the audio output tokens OpenAI bills (#52317)
- Fixed SVG authoring tokens in OpenAI image responses never being billed (#52571)
- Fixed uncached system prompts on GPT-6.2 by sending bridged system prompts as input messages (#52599)
- Fixed `max_input_tokens` for `chatgpt/gpt-5.6-sol`, `chatgpt/gpt-5.6-terra` and `chatgpt/gpt-5.6-luna` to 922000
  (#52614)
- Fixed 400 on very long system prompts sent with `truncation: auto` through chat-to-Responses translation (#52964)
- Fixed `gpt-6-rosalind` long context and cache write prices being billed 50% too high (#53050)
- Fixed chat and embedding requests failing when the `Authorization` header is omitted, broken since v1.108.1 (#53132)
- Fixed `gpt-4o-mini-tts` spend running 20 to 35 percent above OpenAI's bill (#53150)
- Fixed OpenAI-compatible backend errors dropping `error.param` and nesting the body in `error.message` (#53217)
- Changed upstream 403 on OpenAI-style providers to raise `PermissionDeniedError` without retries (#52179)
- Changed OpenAI 403 `invalid_request_error` responses to raise `PermissionDeniedError` (#53177)

</details>

<details><summary><b>Azure</b> (15)</summary>

- Added Azure US Government cost map rows for `gpt-5.6`, `gpt-4.1`, `gpt-4o` and `ada-002` (#52135)
- Added pricing for Azure `gpt-6.2-astra`, `gpt-6.2-sol` and `azure_ai/Microsoft-Decision-1.1` (#52293)
- Added `azure_ai/kimi-k3.1-pro` pricing so calls are no longer tracked at $0 (#52873)
- Fixed pass-through `GET` and `DELETE` without a body sending `{}` upstream and returning 400 (#50833)
- Fixed Azure Responses models losing `phase` on replay and streamed text deltas missing `phase` (#51059)
- Fixed Azure Document Intelligence OCR ignoring `extra_body` options like `pages` and `outputContentFormat` (#51102)
- Fixed chat and Messages failing with 400, 401 or 404 on Foundry project and `/openai/v1` base URLs (#51144)
- Fixed `reasoning_effort` being rejected or dropped on Azure AI DeepSeek V4 Flash and Pro (#51775)
- Fixed unclosed session warnings after Azure and base64 embedding clients are evicted from the cache (#52266)
- Fixed Compact failing with 500 on a Foundry model router by calling Azure Responses natively (#52474)
- Fixed Azure AI Foundry GPT-5 Chat receiving the legacy token field instead of `max_completion_tokens` (#52680)
- Fixed `azure_ai/` chat and embeddings returning 404 on Azure OpenAI resource URLs (#52759)
- Fixed Azure bridged streams emitting chunks with a null `model` (#53126)
- Fixed chat calls on mixed Azure groups reaching batch-only deployments and getting 400 (#53454)
- Changed `azure/gpt-image-1.5` retirement date to 2027-06-16 and set a successor for `azure_ai/Codestral-2501` (#52699)

</details>

<details><summary><b>Anthropic</b> (11)</summary>

- Added advisories for repeated observed Anthropic prompt cache misses (#51943, #51973)
- Added forwarding of `diagnostics` on `/v1/messages` to Anthropic (#52969)
- Fixed Anthropic Messages 400 `extra_body: Extra inputs are not permitted` by sending `extra_body` fields at top level
  (#48373)
- Fixed 401 from the Rust gateway for Anthropic SDK clients that send the key as `X-Api-Key` (#49410)
- Fixed Anthropic and Bedrock failing on history where one tool call's arguments hold several JSON objects (#52216)
- Fixed 400 on `temperature=1` for Claude models that removed sampling params, broken since v1.110.0 (#52341)
- Fixed adaptive thinking being dropped on tool-call follow-up turns when `modify_params` is on (#52615)
- Fixed Responses tool results losing the references needed to load deferred tools (#52977)
- Fixed streams failing when a `data:` line is not a JSON object, across chat, responses and `/v1/messages` (#53393)
- Fixed `/v1/messages` failing under `anthropic-version: 2026-10-21` when `temperature`, `top_p` or `top_k` is set
  (#53407)
- Changed Claude subscription OAuth usage covered by the seat allowance to log $0, with overage at API rates (#52901)

</details>

<details><summary><b>AWS Bedrock</b> (31)</summary>

- Added `us.` and `global.` cost map rows for Daybreak Blue and Daybreak Red (#52122)
- Added pricing for Bedrock Mantle models under `bedrock_mantle/` and `bedrock/mantle/`, fixing Haiku 4.5 cost (#52231)
- Added Bedrock pricing rows for OpenAI GPT-6.2 Astra and GPT-6.2 Sol (#52332)
- Added deprecation dates for GovCloud Mantle Nemotron Nano 12B v2 and 9B v2 (#52552)
- Added per-caller STS session tags and session names for Bedrock `AssumeRole` (#52978)
- Fixed native chat and `/v1/responses` calls ignoring `aws_bedrock_runtime_endpoint` (#50582)
- Fixed Bedrock prefill 400 on Claude 5.x when the last user message is empty (#50701)
- Fixed Bedrock embedding `extra_body` values being ignored in favor of LiteLLM defaults (#51710)
- Fixed `guarded_text` parts in system and assistant messages being dropped on Bedrock (#51776)
- Fixed `bedrock/<region>/<model>` on `/v1/messages` ignoring the region, including GovCloud models (#52136)
- Fixed Bedrock passthrough logs missing the prompt, request settings and stream flag (#52146)
- Fixed Bedrock `ca.` inference profiles dropping `reasoning_effort` and logging no cost (#52152)
- Fixed Bedrock Claude prompt caching turning off when `supports_prompt_cache_breakpoint` is false, broken since
  v1.106.0 (#52180)
- Fixed `bedrock_mantle/openai.gpt-6.2-sol` and `-astra` failing through the proxy (#52359)
- Fixed missing Ultrafast pricing for `bedrock_mantle/openai.gpt-6.2-astra` and aligned GPT-6.2 rows with AWS cards
  (#52464)
- Fixed ConverseStream and native passthrough billing Priority streams at the default tier rate (#52565)
- Fixed token counting for GovCloud Mantle Claude models using the commercial `us-east-1` endpoint (#52708)
- Fixed Claude on Bedrock dropping the BM25 tool search tool from chat requests (#52959)
- Fixed Nova embedding prompt tokens and spend to follow the count Bedrock meters (#53142)
- Fixed Nova 2 embedding cost ignoring text sent beside an image (#53296)
- Fixed Nova 2 audio and video embeddings billing a flat 768 tokens instead of the clip length (#53307)
- Fixed native Bedrock chat dropping caller-supplied cache checkpoints under `drop_params` (#53370)
- Fixed Bedrock `model_id` profile models failing beside an ARN model and `base_model` billing 0 (#53461)
- Fixed SageMaker and Bedrock agent streams returning an empty 200, now 502 when AWS sends no events (#53482)
- Fixed 400 on `tool_choice` for Bedrock Mistral Large 3 and Ministral 3 (#53589)
- Fixed Bedrock token counting returning 500, now 401 when AWS credentials are missing (#53593)
- Changed Converse structured output for GPT models to also send `text.format.strict` (#52419)
- Changed Claude Platform on AWS `/v1/messages` to be served by the Rust path (#52681)
- Changed `bedrock/mantle/` GovCloud calls to bill at GovCloud rates, about 20% higher than before (#52864)
- Changed GovCloud Claude models to use Bedrock native structured output for `response_format` JSON schemas (#53175)
- Changed Bedrock count-tokens pass-through 400 and 429 refusals to log as warnings, not errors (#53595)

</details>

<details><summary><b>Vertex AI and Gemini</b> (35)</summary>

- Added Meta Muse models on Vertex AI with native Responses routing (#50768)
- Added Google's finish reason in `provider_specific_fields` on the last streamed Gemini chunk (#52242)
- Added `gemini/gemini-4-neon` pricing so calls to it are cost tracked (#52640, #52648)
- Added `gemini/genie-4` to the cost map so its spend is tracked (#52872)
- Added explicit text inputs for Gemini embeddings, and invalid local media now returns 400 instead of a retried 500
  (#53135)
- Fixed 400 on every `service_tier` value for Vertex Gemini by sending tier headers (#34959)
- Fixed Gemini Embedding 2 batch cost ignoring media tokens so video inputs billed $0 (#49682)
- Fixed Gemini requests failing when a past tool call has null or truncated arguments (#50020)
- Fixed Gemini image chat returning the thought draft image in `message.images` and `/v1/responses` (#50709)
- Fixed snake_case `generation_config` being dropped on `generateContent` (#51139)
- Fixed one `json_schema` row failing every other row in a Vertex batch file, broken since v1.81.3 (#51790)
- Fixed 400 for `reasoning_effort` set to `xhigh` on `gemini-4-hydrogen` (#52060)
- Fixed `gemini/` image edit with no image returning 500, it now returns 400 (#52087)
- Fixed Gemini image generations and edits failing when `n` is above 1 (#52103)
- Fixed Gemini 400 when a client alters the thought signature carried in a tool call id (#52207)
- Fixed Gemini non-streamed `content_filter` choices dropping Google's finish reason (#52208)
- Fixed Gemini thought signatures being stripped for proxy model names without `gemini` in them (#52212)
- Fixed 400 on Gemini image models for unsupported thinking levels and `logprobs` when `drop_params` is on (#52514)
- Fixed cached input tokens on Gemini and Vertex image generation being billed at the full input rate (#52572)
- Fixed `logprobs` requests still erroring on Gemini models that refuse them when `drop_params` is on (#52700)
- Fixed thinking tokens missing from non-streamed Gemini content filter replies, so cost now includes them (#52930)
- Fixed 500 on `/v1/responses` with Gemini when tool calls are split across assistant turns (#52960)
- Fixed some percent-encoded Gemini file id forms resolving differently in access checks and requests (#53004)
- Fixed `/gemini` file get and delete not checking ownership, non-owner keys now get 403 (#53171, #53210)
- Fixed Gemini streams cut before a finish reason ending as a normal stop, they now raise an error (#53187)
- Fixed blank answers from Gemini malformed finish replies so retries and fallbacks run (#53231)
- Fixed Gemini dropping distinct parallel tool calls that share a name and arguments (#53233)
- Fixed Gemini and Vertex AI silently dropping `video_url` content parts (#53406)
- Fixed 422 on overlapping Gemini `generateContent` calls for small-budget keys (#53412)
- Fixed Gemini tool and response schemas dropping `const`, which returned `{}` or `null` values (#53413)
- Fixed Gemini 3+ dropping web search beside function tools and now reports `web_search_call` items (#53423)
- Fixed Vertex image edits redrawing a new picture each turn and failing with 400 on the third turn (#53435)
- Changed Claude on Vertex AI `/v1/messages` to be served by the Rust path (#52314)
- Changed Gemini to keep mid-conversation system messages in place so prompt caching hits (#53623)
- Improved the 400 error for `n > 1` with image `modalities` on Vertex Gemini chat and Responses (#53598)

</details>

<details><summary><b>Other providers</b> (50)</summary>

- Added Moonshot Kimi K3 and Together AI Inkling model support (#33922)
- Added Vispark provider with Vision Small, Medium and Large models (#41192)
- Added Gradium text-to-speech on `/v1/audio/speech` (#46427)
- Added Sarvam Token Factory models such as `glm5.3` and `gemma4`, with pricing and `reasoning_effort` support (#49792)
- Added NVIDIA NIM model discovery in Add Model and refreshed the bundled catalog (#50439)
- Added ResetData provider and stopped sending `OPENAI_API_KEY` to keyless JSON-configured providers (#50819)
- Added a LiteLLM `User-Agent` to Sarvam chat requests (#52012)
- Added `dashscope` qwen4-max and the `max` reasoning effort for ChatGPT GPT-5.6 (#52097)
- Added 8s clip prices for Fal Pixverse effects, transition and extend, which recorded $0 spend (#52107)
- Added `deprecation_source` and `successor_model` to retired `github_copilot` rows (#52160)
- Added `github_copilot` pricing for MAI Code 2 and MAI Code 2 Flash so spend is no longer zero (#52338)
- Added fal_ai pricing for HeyGen Avatar 6 and Microsoft MAI-Image-2.7 endpoints (#52340)
- Added automatic `copilot-integration-id` header for GitHub Copilot with a custom GitHub App (#52386)
- Added `github_copilot` pricing for GPT-6.2 Astra and GPT-6.2 Sol so spend is no longer zero (#52395)
- Added `together_ai/Qwen/Qwen4-Max` pricing so Together AI spend no longer logs as zero (#52487)
- Added Gnani Prisma v2.5 and v3 REST transcription support (#52520)
- Added zero pricing for Cohere free-tier Command A Reasoning, Translate and Vision (#52687)
- Added `fal_ai` Iris-Z depth estimation pricing, previously tracked at $0 (#52715)
- Added cost map rows for fal.ai Ideogram 4.6 text to image and edit (#52927)
- Added pricing for the Fireworks US-only Kimi K3.1 Pro endpoint (#53377)
- Added the Perplexity Orchestrator provider with `perplexity_orchestrator/` models and cost tracking (#53583)
- Fixed Cohere v2 chat ignoring `tool_choice` and rejecting `reasoning_effort` and `json_schema` `response_format`
  (#50834)
- Fixed 400 on GitHub Copilot models with a key ref and an empty or whitespace stored key (#52032)
- Fixed explicit reasoning settings being dropped or rejected on OpenCode Go chat completions (#52156)
- Fixed a stale input limit for Baseten Kimi K3.1 Pro (#52158)
- Fixed `/v1/messages` mid-conversation system reminders being rewritten as user turns on Databricks Claude Opus 5.5
  (#52214)
- Fixed Together Kimi-K3.1-Pro sending `reasoning_effort: max` upstream as `high` (#52294)
- Fixed fal_ai Seedance 2.5 1080p videos being billed at the 720p rate (#52304)
- Fixed DashScope 1h cache writes being billed at the 5m rate (#52331)
- Fixed `dashscope/qwen4-max` cache reads and writes billed at the input price (#52334)
- Fixed Groq replies without `service_tier` failing with 400 on chat and 500 on `/v1/messages` (#52431)
- Fixed Ollama embeddings failing with 400 when `prompt_eval_count` is missing from the response (#52432)
- Fixed automatically selected advanced Tavily searches being priced as basic (#52564)
- Fixed Groq Whisper transcriptions returning no cost (#52570)
- Fixed Voyage `voyage/` embeddings ignoring `VOYAGE_API_BASE` (#52645)
- Fixed Codex CLI on `gpt-5.6-*` always returning 400 through the `chatgpt` provider (#52731)
- Fixed SAP replies from Gemini 3.x being rejected when `reasoning_content` is a list (#52741)
- Fixed four Fireworks AI spot router models being billed above the price Fireworks now lists (#52928)
- Fixed Fireworks AI `deepseek-v4p1-flash-1017` ultrafast price at twice the listed rate and added its `-flex` router id
  (#52947)
- Fixed wrong spend for Fireworks AI router calls on chat completions and `/v1/messages` (#52973)
- Fixed W&B `wandb/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B` output price to $0.47 per 1M tokens (#52983)
- Fixed `together_ai/tencent/Hy4` spend tracking at zero by adding its pricing (#52985)
- Fixed Databricks `gemini-4-carbon` and `gemini-4-hydrogen` prices to the Databricks rates (#52986)
- Fixed Perplexity image embedding spend, which was logged up to 20x under the real charge (#53125)
- Fixed Together AI speech cost for per-character priced models like `orpheus-3b-0.1-ft` (#53130)
- Fixed Mistral on Vertex AI and Bedrock returning 400 for tool call ids that are not 9 characters (#53416)
- Fixed OCI streams failing after one token with 500 "cannot use a decompressobj multiple times" (#53439)
- Fixed vLLM errors relaying `error.type` as `BadRequestError` instead of the provider's type (#54031)
- Improved SAP chat and embedding calls by caching the OAuth token instead of fetching one per call (#49260)
- Improved GitHub Copilot errors to say whether the key is wrong or the connection is missing (#52352)

</details>

<details><summary><b>Chat completions</b> (11)</summary>

- Fixed custom provider streams crashing with `APIConnectionError: 'is_finished'` when a chunk omits a field (#43501)
- Fixed internal MCP and `fake_stream` params being sent in provider request bodies, causing 400 errors (#46083)
- Fixed 500 on a non-object `extra_headers`, which now answers 400 naming the field (#50581)
- Fixed custom prompt manager system messages being sent twice per async call and on SDK fallbacks (#51836)
- Fixed Gateway chat completions returning 501 on `max_tokens`, `top_p` and `stop` for Bedrock and Anthropic (#52211)
- Fixed failed llama-3 requests returning their error about 23 seconds late without Hugging Face access (#52232)
- Fixed comma-separated `model` with `stream: true` returning 500 after billing both providers, now returns 400 (#52264)
- Fixed non-streaming path-model chat responses returning the provider model name instead of the alias (#53192)
- Fixed `stream_timeout` being ignored on async streams and timeouts returning 500 instead of 408 (#53442)
- Fixed streamed chat with `n` above 1 giving `delta.role` to only one choice (#53582)
- Changed `previous_response_id` on chat completions and Messages to return 400 (#53038)

</details>

<details><summary><b>Responses API</b> (20)</summary>

- Fixed cancelled polling responses completing later and the model call continuing to bill after cancel or delete
  (#49384)
- Fixed audio output on bridged endpoints returning an empty 200, now 400 unless `drop_params` is on (#49960)
- Fixed Responses WebSocket logging only the first refused turn per socket and delaying failure rows (#50731)
- Fixed `GET /v1/responses/{id}/input_items` ignoring `limit`, `order`, `after`, `before` and `include` (#51259)
- Fixed tool call arguments arriving empty when Codex models send them only in done events (#52069)
- Fixed streamed `/v1/responses` requests staying in memory until a full garbage collection (#52215)
- Fixed duplicate `authorization` headers going upstream and causing 401 from OpenAI (#52259)
- Fixed streaming `/v1/responses` calls being retried and replaying events after a reasoning item reached the client,
  broken since v1.111.0-rc.1 (#52461, #52616)
- Fixed 500 on `/v1/responses` and 400 on `/v1/responses/input_tokens` when bridged requests send object `input`
  (#52483)
- Fixed truncated Responses streams ending with `response.completed` instead of an incomplete status (#52489)
- Fixed stored Responses chains billing the system prompt twice (#52694)
- Fixed changing Claude Code billing metadata preventing prompt cache reuse (#52732)
- Fixed lifecycle events after output being discarded when a Responses stream fails (#52858)
- Fixed Codex hanging when a provider call fails over the Responses websocket, errors now carry the HTTP status (#52874,
  #52942)
- Fixed system prompt caching on GPT-6.2 requests that use the default `store: true` (#52906)
- Fixed `drop_params` not dropping unsupported `temperature` on OpenAI o-series Responses requests (#53234)
- Fixed Responses WebSocket closing with code 1011 on an `http://` `api_base` (#53240)
- Fixed Codex `compaction_trigger` on `/v1/responses` returning no compaction item for Claude on Bedrock (#53266)
- Fixed cut `/v1/responses` streams on Claude billing an estimate or logging no spend row (#53394)
- Fixed Codex over `ws /v1/responses` failing after its first tool call on providers without native WebSocket (#53410)

</details>

<details><summary><b>Messages API</b> (9)</summary>

- Fixed the OpenAI stream running on after a bridged `/v1/messages` stream is closed early (#51274)
- Fixed several Rust gateway `/v1/messages` parity bugs in Bedrock signing and Anthropic base URL handling (#52042)
- Fixed `/v1/messages` thinking blocks lacking a `signature` and bridged `openai/` output returning `content: []`
  (#52116)
- Fixed `/v1/messages` downloading the Anthropic beta headers map on every cold worker (#52188)
- Fixed prompt cache misses on stateless Messages requests to GPT-6.2 that include dropped continuation params (#52743)
- Fixed thread refusals losing their error codes and triggering deployment cooldown (#53292)
- Fixed `/v1/messages` streaming sending empty tool inputs when OpenAI sends arguments only at the end (#53306)
- Fixed streaming `/v1/messages` sending only pings until the turn ended when the proxy adds its retrieve tool (#53658)
- Changed Claude on Bedrock Mantle `/v1/messages` to be served by the Rust gateway (#52328)

</details>

<details><summary><b>Realtime</b> (7)</summary>

- Added Azure `gpt-live-1` sessions on `/v1/live/sessions` (#53238)
- Added Gemini Live avatar support on `/v1/realtime` for Vertex AI (#53270)
- Added `gpt-live-1` over WebRTC with sideband attach, and billing of Realtime WebRTC calls against budgets (#53282,
  #53548)
- Fixed push-to-talk transcription splitting into several transcripts under a `realtime_input_transcription` guardrail
  (#50594)
- Fixed realtime WebSocket routing ignoring a team's model alias (#52124)
- Fixed Gemini and Vertex Live barge-ins reporting a completed response instead of a cancelled `response.done` (#52596)
- Fixed 403 on Realtime WebSocket and 401 on WebRTC calls when the `Bearer` scheme is not capitalized (#53259)

</details>

<details><summary><b>Embeddings, images and audio</b> (7)</summary>

- Fixed custom image handlers not receiving `n`, `size`, `quality`, `response_format` and `user` (#52051)
- Fixed `additional_drop_params` ignoring provider-specific embedding params like `input_type` (#52098)
- Fixed `additional_drop_params` being ignored as a tuple or with non-string entries on image calls (#52390)
- Fixed 500 on image generation when the upstream returns a null `cached_tokens` in usage (#52857)
- Fixed custom embedding HTTP clients losing upstream error statuses (#52904)
- Fixed empty usage logged for transcriptions with `text`, `srt`, `vtt` formats and for Groq (#53256)
- Improved `/v1/audio/speech` to stream audio as it arrives and log spend for `stream: true` (#46222)

</details>

<details><summary><b>Batches and files</b> (3)</summary>

- Fixed wildcard keys like `gpt-*` not using the team's deployment on files, batches and RAG routes, broken since
  v1.96.0 (#49744)
- Fixed batch uploads with alias rows failing on model-routed JSONL files (#51843)
- Fixed Vertex and Bedrock batches counting 0 input tokens against `model_batch_enqueued_token_limit` (#53257)

</details>

<details><summary><b>Vector stores</b> (2)</summary>

- Added YAML-configured fallbacks for unified vector store search when a store is unavailable (#52093)
- Added failover of native vector store search passthrough to the store's configured `fallbacks` (#52856)

</details>

<details><summary><b>Token counting</b> (4)</summary>

- Fixed token counting for custom-named deployments to use the `base_model` tokenizer (#50734)
- Fixed tokenizer to match tiktoken on lone surrogates and out-of-range token ids (#51720)
- Fixed `count_tokens` undercounting for grok-4.3 hosts and Azure `grok-4-1-fast-non-reasoning` (#53418)
- Fixed token count routes ignoring the caller's team, tags and aliases when picking a deployment (#53425)

</details>

<details><summary><b>MCP</b> (11)</summary>

- Added Parallel's free web search server to the MCP discovery registry (#52141)
- Fixed GitHub MCP sign-in looping on the connect page, broken since v1.107.0 (#51788)
- Fixed 401 and 500 errors on keyed MCP servers when the MCP JWT signer is on (#51867)
- Fixed 503 on every hosted admin MCP request for proxy admins on proxies with large key and team data (#52096)
- Fixed `registry.json` showing the alias as description and title instead of the saved description and server name
  (#52319)
- Fixed `/mcp` flattening an upstream `-32042` URL elicitation error into text instead of a JSON-RPC error (#52384)
- Fixed repeated MCP sign-in prompts when several permission refusals happen at once (#52809)
- Fixed MCP OAuth token refresh forgetting a missing scope so reconnecting left the tool broken (#53200)
- Fixed MCP `/authorize` redirecting forever when the dashboard session key is dead (#53383)
- Changed MCP tools that cost nothing to stay callable for users at or over their budget (#52130)
- Changed gateway DCR registration for MCP OAuth bridges to opt-in, fixing `403 oauth_principal_mismatch` (#53059)

</details>

<details><summary><b>Agents</b> (1)</summary>

- Fixed Pi context compaction not emitting LiteLLM Compaction events (#52655)

</details>

<details><summary><b>Guardrails</b> (16)</summary>

- Added an opt-in `pre_call` scan of tool descriptions as text for the PANW and Presidio guardrails (#50301)
- Added image scanning on `/apply_guardrail` with a Bedrock guardrail (#51016)
- Added Model Armor scanning of MCP tool results with `post_mcp_call` (#51887)
- Added opt-in Bedrock guardrail scan of tool-call arguments and tool descriptions (#52999)
- Added `reject_unregistered_guardrails` to reject requests that name an unregistered guardrail (#53214)
- Fixed rewritten `tool_calls` from the Generic Guardrail API not reaching the client (#50413)
- Fixed `/apply_guardrail` requests not being logged, including blocked ones, with verdict and cost (#51014)
- Fixed the Alice guardrail sending each prompt to Alice four times (#51392)
- Fixed Gray Swan guardrail treating `error: true` or invalid scores as clean, now follows `fail_open` (#52191)
- Fixed per-request `extra_body` not reaching generic guardrail API services (#52438)
- Fixed post-call `MASK` leaving reasoning text unmasked on `/v1/responses` output (#52504)
- Fixed `/v1/messages` guardrail rewrites dropping `tool_result` `is_error` and system `output_config` (#52828)
- Fixed policy template competitor name generation returning no names with newer OpenAI models (#53311)
- Fixed `tool_permission` returning 400 on every Gemini `streamGenerateContent` stream (#53600)
- Changed Straiker streaming to hold tool calls for the verdict and log blocked prompts to callbacks (#51872)
- Changed `/v1/messages` guardrails to see Anthropic's `web_search` tool and decide whether it reaches the provider
  (#53376)

</details>

<details><summary><b>Caching</b> (9)</summary>

- Added the option to exclude embeddings from response caching (#52902)
- Fixed cache hit logs showing `us-central1` instead of the deployment's `vertex_location` (#52150)
- Fixed high memory on large cached requests and cache misses when `max_tokens` was lowered (#52267)
- Fixed async Redis calls failing when `ssl: false` is set together with `ssl_check_hostname` (#52344)
- Fixed proxy boot crash when `cache_params.default_redis_ttl` is set with a Redis cache (#52440)
- Fixed `Cache-Control: no-cache` and `no-store` request headers being ignored (#52840)
- Fixed repeated requests missing the response cache when OpenTelemetry tracing is on (#52971)
- Fixed error when repeating cached Anthropic Responses SDK calls (#53188)
- Fixed cache hits changing the stored finish reason on tool call responses (#53236)

</details>

<details><summary><b>Routing and fallbacks</b> (20)</summary>

- Added opt-in priority queues for async non-streaming chat after upstream 429 or 529 responses (#51892)
- Added optional conversation limit so the complexity router classifies short asks in long conversations (#52183)
- Added selecting conversation headers for router session affinity (#52193)
- Added retries, fallbacks and cooldowns from `router_settings` to the native gateway (#52274)
- Added an option to reject raw model name collisions across model groups (#52895)
- Added an optional classifier output limit for auto routers, settable from the dashboard (#52979)
- Added gateway sharing of router cooldowns, allowed-fails counts and usage through Redis (#53060)
- Fixed request tags being ignored for routing when pre-call guardrails run (#50488)
- Fixed priority request headers and counters stopping after a priority pool's tokens run out (#52081)
- Fixed streamed `/v1/messages` and `/v1/responses` dropping one error when a cross-group fallback also fails (#52217)
- Fixed native gateway not retrying or falling back on `/v1/messages` streams that fail before content (#52466)
- Fixed fallbacks being skipped when a rerouted request's picked deployment fails (#52510)
- Fixed team order and weighted failover on Responses, Messages and SDK requests (#53264)
- Fixed one caller's bad credential cooling down a shared deployment for every other caller (#53431)
- Fixed concurrent `/vertex_ai/*` calls all landing on one deployment with least-busy routing (#53588)
- Fixed streamed responses missing from deployment TPM and cached input tokens missing from team per-model TPM (#54489)
- Changed `silent_model` mirroring so clients can no longer opt out with `is_silent_experiment` in metadata (#52083)
- Changed content policy errors with no matching `content_policy_fallbacks` entry to use generic `fallbacks` (#52132)
- Changed `fallback_on_unsupported_params: false` to return provider 413 and 422 errors to the caller (#52195)
- Improved large routers by reading cooldowns only for the deployments a request can use (#52913)

</details>

<details><summary><b>Cost tracking and pricing</b> (40)</summary>

- Added pricing for OpenRouter and Perplexity decisions models and lowered `pplx-decider-v1-27b` input to $0.02/1M
  (#45476)
- Added key and user metadata objects to daily activity usage export rows (#49360)
- Added cost map rows for Fal Seedance 2.5 Flash, Cloudflare Inkling 2 Small and Fal Pixverse clips (#51929)
- Added `pricing_currency` so chat completion requests can declare token prices in another currency (#51934, #51971,
  #51979)
- Added `fal_ai/bria/rmbg-3` pricing (#52041)
- Added cost map rows for Databricks, fal_ai and Bedrock EU models and updated fal_ai H3 Max rates (#52162)
- Added pricing for fal_ai Kling Image V4, Azure `gpt-6-luna` flex and Bedrock Mantle Claude 5.5 (#52299)
- Added per-app surcharge percentages on customer requests instead of one gateway-wide value (#52406, #52492)
- Added missing Bedrock regional, Mantle and Azure Government pricing so costs no longer fall back to other regions
  (#52458)
- Added `azure/us-gov/gpt-4o-mini` pricing and removed a wrong deprecation date from `claude-mythos-preview` (#52557)
- Added pricing for `github_copilot/gemini-4-neon` (#52704)
- Added replacement models and deprecation links for 286 more dated model listings (#52710)
- Added GMI Gemini 4 Hydrogen to the cost map and refreshed Azure and Together retirement dates (#52763)
- Added replacement models for more dated models in the model price map (#52893)
- Added Together, Perplexity, InferenceAPIs and AssemblyAI pricing rows and filled model metadata (#52912)
- Added Baseten `baseten-bison-latest` and `baseten-groundhog-latest` decision models to the cost map (#53165)
- Added `runwayml/seedance2_5_flash` video model pricing (#53166)
- Added retirement dates for Databricks `gpt-5` and `gpt-5-mini` (#53168)
- Fixed custom model prices silently not saving despite a successful response (#48746)
- Fixed forwarded Anthropic credentials on `/v1/messages` ignoring a deployment's custom prices, broken since v1.109.0
  (#52313)
- Fixed pass-through spend rows logging 0 prompt and completion tokens, broken since v1.110.0 (#52527)
- Fixed Responses dropping the file-search charge when web search runs in the same request (#52555)
- Fixed wrong limits, prices and capability flags on several registry models and added recent models (#52619)
- Fixed Fireworks AI `kimi-latest` being costed at the Kimi K3 rate instead of Kimi K3.1 Pro (#52634)
- Fixed Databricks GPT-6.2 Astra and Sol being priced at OpenAI rates instead of Databricks DBU rates (#52635, #52762)
- Fixed `generateContent` spend showing under `/chat/completions` or no endpoint on the Usage page (#52701)
- Fixed `together_ai/Qwen/Qwen4-Max` being priced at the launch rate instead of the promotional rate (#52814)
- Fixed custom priority prices for image input and cached image tokens being dropped in billing (#52972)
- Fixed an extra spend row for forwarded-credential requests that time out after a retry, broken since v1.110.2 (#53072)
- Fixed $0 logged cost for Azure AI GPT-5.6 and OpenRouter DeepSeek V4 requests (#53149)
- Fixed speech billing ignoring a deployment's custom `input_cost_per_character` (#53265)
- Fixed charges from failed requests being dropped when error logs are disabled (#53271)
- Fixed logged spend for `gpt-4o-mini-tts` `aac` and `flac` speech running about 19% above OpenAI's bill (#53308)
- Fixed a failed fallback writing two billed failure rows for one timed-out call (#53313)
- Fixed Fireworks DeepSeek V4.1 Flash 1017 pricing and ChatGPT sign-in input windows in the cost map (#53331)
- Fixed `$0` cost and missing `x-litellm-response-cost` header on image generations with custom `litellm_params` pricing
  (#53994)
- Fixed Prometheus budget gauges double-counting request cost and Rust spend deliveries never applying (#54074)
- Changed FOCUS export to the 1.5 schema and removed the `ProviderName` and `PublisherName` columns (#52105)
- Changed `xai/grok-build-0.1` to end of life on 2026-11-19 in the model price map (#53167)
- Changed fal.ai FLUX 3 Max video pricing to the regular rate after the promotion ended (#53670)

</details>

<details><summary><b>Logging and observability</b> (21)</summary>

- Added an OTel span for every failed retry and fallback attempt (#50310)
- Added opt-in prefix block hashes in spend logs for workload replay (#52120)
- Fixed settings refreshes starting extra generic API logger flush loops and keeping an old logging header (#50879)
- Fixed OTel V2 still sending Langfuse traces to key or team hosts that were refused (#51344)
- Fixed spend-log retention never deleting guardrail index rows, which grew by one row per request (#51518)
- Fixed streaming success logging callbacks sometimes disappearing before they finish (#52067)
- Fixed disconnected streams logging an invented finish reason, now `finish_reason_unspecified` when unknown (#52088)
- Fixed async Interactions stream success logging being lost, dropping spend logs and callbacks (#52300)
- Fixed stale request fields in streaming failure callbacks and failed attempts holding finished requests in memory
  (#52408)
- Fixed `DD_TAGS` not being sent on Datadog logs and LLM Observability spans (#52415)
- Fixed provider failures after a client disconnect never reaching failure callbacks (#52450)
- Fixed `turn_off_message_logging` leaving generated images in logged Chat Completions and Responses output (#52605)
- Fixed Responses API traces and Prometheus deployment metrics showing `None` instead of the real provider (#52622,
  #52709)
- Fixed duplicate success logging on cached `responses` calls with large base64 images (#52852)
- Fixed model group rate limit callbacks missing `exception` in kwargs on async router failures (#52861)
- Fixed warnings from background tasks such as `Redis subscribe failed, retrying` missing from the proxy log (#53539)
- Fixed Rust gateway log lines printing raw secret values, now shown as `REDACTED` (#53714)
- Fixed `authorization_token` values showing in debug logs, now shown as `REDACTED` (#53740)
- Fixed spend logs and daily usage counting requests that failed authentication (#54990)
- Changed spend logs `key_alias` filter to an exact match, which fixes slow queries on large logs (#47795)
- Changed plain Python logs to print a Rust log line's fields after the message (#53717)

</details>

<details><summary><b>Keys, teams and auth</b> (49)</summary>

- Added support for signed-in Cursor CLI subscriptions (#52205)
- Added mapping of customer org, customer member and customer team from JWT claims (#52399)
- Added configurable customer identity headers so nonstandard tenant and user headers are read on inference requests
  (#52467)
- Added a per-app setting that controls whether requests may create unknown customer organizations or members (#52485)
- Added current budget-window spend to `/user/info`, `/v2/user/info` and `/team/info` (#52673)
- Added percentage-based team budget email alerts through `metadata.max_budget_alert_emails` (#52859, #52860)
- Added budget alert webhook events for `app`, `app_customer_org` and `app_customer_member` scopes (#52955)
- Added custom additional spend windows for customer budgets beyond monthly and yearly (#52976)
- Added linked shared budget templates for app member budgets (#52989)
- Added customer header requirements per gateway, team or key (#53045)
- Added carryover of unused budget into the next period with a cap (#53309)
- Fixed `GET /audit` returning 500 for pages holding key or team update rows, broken since v1.108.0 (#50929)
- Fixed `/scim/v2` errors to use the RFC 7644 SCIM Error schema so Okta shows the reason (#51322)
- Fixed budget reservations reading output caps the provider never sees, letting parallel calls overspend, broken since
  v1.102.0 (#51752)
- Fixed `enforce_fallback_model_access` using a client-sent `model_group_alias` instead of the saved one (#52077)
- Fixed raised team `rpm` or `tpm` limits not applying to throttled keys until the key cache expires, broken since
  v1.111.0 (#52169)
- Fixed a view-only Default Role being ignored for users with no stored role, who could still create keys (#52295)
- Fixed wrong keys on a no-database proxy returning 400 or being accepted, now returns 401 (#52349)
- Fixed a JWT key mapping without `jwt_issuer` being ignored for 5 minutes when `issuers` is set, broken since v1.103.0
  (#52350)
- Fixed `model_max_budget` on a model group ignoring requests sent under its global aliases (#52385)
- Fixed exhausted member, end user and organization limits being skipped before the body read when the team is not
  cached (#52388)
- Fixed JWT team callers getting 403 on subpaths of a granted pass-through endpoint (#52397)
- Fixed DB model credentials returning as ciphertext after rotating the master key with `LITELLM_SALT_KEY` set (#52413)
- Fixed 401 `No api key passed in` when a client lists `x-litellm-api-key` in the `Connection` header (#52427)
- Fixed custom auth requests ignoring the key's own `max_budget` (#52654)
- Fixed two first JWT sign-ins of one new user racing and one failing (#52756)
- Fixed keys with no user being able to read other userless keys' info through `/key/info` (#52838)
- Fixed a stalled model access group registry scan blocking later authentication requests (#52899)
- Fixed failed team database reads reporting 404 `Team doesn't exist in db`, now 503 (#52923)
- Fixed org admin spend log reads not following the organizations they administer (#52943)
- Fixed master key rotation leaving some stored secrets encrypted under the old key (#52998)
- Fixed `budget_limits` windows resetting at the wrong time when `litellm_settings.timezone` is not UTC (#53012, #53020)
- Fixed the Rust gateway not reading the `api-key` header ahead of `x-api-key` like the proxy (#53026)
- Fixed customer auth errors naming built-in headers instead of the configured custom headers (#53043)
- Fixed known app customers receiving 503 when PostgreSQL goes down (#53056)
- Fixed budget resets overwriting newer limits set through `/key/update` (#53064)
- Fixed daily and monthly budget windows reopening or miscounting across DST changes (#53065)
- Fixed budget windows like `45m` resetting before their full interval elapsed (#53151)
- Fixed zero spend recorded on operator OAuth deployments when an invalid `Authorization` header is sent (#53170)
- Fixed proxy admins signed in through OAuth logging no user email (#53184)
- Fixed 401 on JWT team reads during a database outage, which now answers `503` after a retry (#53260)
- Fixed proxy startup failing on `audience` and `public_key_url` under `litellm_jwtauth` (#53288)
- Fixed zero-budget keys getting 200 on Google `generateContent` URLs that leave the model out of the path (#53404)
- Fixed 500 on `/key/generate` with an organization and `model_rpm_limit` or `model_tpm_limit` (#53447)
- Changed `/spend/logs` so every key reads its own rows and out-of-scope filters return 403 (#52449)
- Changed `GET /customer/info` to require the proxy admin role (#52451)
- Changed unknown JWT team claims to return a generic 401 instead of a 404 naming the team (#53044)
- Changed key and team `budget_limits` to return 422 for negative caps, bad durations and duplicate windows (#53218)
- Improved `/team/info` and `/team/member_update` by paging team members instead of loading full rosters (#51885)

</details>

<details><summary><b>Admin UI</b> (53)</summary>

- Added Simplified Chinese (zh-CN) to the Admin UI account menu language options (#48257, #52990)
- Added Cmd/Ctrl+B shortcut to toggle the dashboard sidebar (#51257)
- Added opt-in bulk actions for virtual keys on the Virtual Keys page (#52138)
- Added email labels, bulk actions and threshold editing to Manage alerts (#52139)
- Added reuse of saved budget groups for customer organizations (#52411)
- Added per-app budgets for customers on the Usage page, with an app defined as a Team, Project or Virtual Key (#52477,
  #52493, #52608)
- Added CSV export of the full skill download history (#52569)
- Added token usage and cache costs to the Customer Portal (#52601)
- Added app-scoped read access to Customer Management for non-admins through object permissions (#52781)
- Added health status on AI Hub for models published through a wildcard such as `bedrock/*` (#52875)
- Added linking of overall app budgets to shared budget presets (#52946)
- Added app groups with shared budgets and usage in Customer Management (#53232)
- Added custom team metadata to the team settings view without needing edit mode (#53459)
- Added a badge in Cost Tracking settings when `config.yaml` controls cost margins (#53475)
- Added CSV export to the Request Logs page (#53501)
- Fixed Admin UI buttons and Aria Agent questions failing when served over plain HTTP (#52129)
- Fixed Aria Agent date tools returning 400 on DeepSeek model groups (#52189)
- Fixed SSO login redirecting to `http://` behind TLS termination, broken since v1.108.0 (#52213)
- Fixed Logging Callbacks delete for `config.yaml` rows, which are now marked and cannot be deleted from the UI (#52507)
- Fixed auto router setup not recognizing `in.` and `ca.` Bedrock inference profiles (#52574)
- Fixed temporary budget increases replacing permanent custom limits in Customer Management (#52787)
- Fixed the env-credential login warning linking to Quick Start instead of the step that disables it (#52788)
- Fixed missing spacing below the Add Fallbacks button (#52793)
- Fixed user Details showing the old role after saving a role change until reload (#52991)
- Fixed auto-router strategy changes replacing the simple setup with advanced controls (#53054)
- Fixed Create Key offering teams that block member keys (#53139)
- Fixed 403s on compliance checks when opening a log as a user with an explicit Models list (#53160)
- Fixed saved team policies looking empty after reopening a team (#53434)
- Fixed picking a member model replacing the inherited model list when extending a member key (#53445)
- Fixed SSO users without email showing a UUID as their name and in owner search (#53476)
- Fixed the Logs public model filter returning zero rows (#53489)
- Fixed the log details drawer showing only the user ID instead of email for internal users (#53499)
- Fixed keys that never reset hiding their lifetime spend on the key Spend card (#53537)
- Changed Projects to show by default for admins and removed the Projects toggle (#49391)
- Changed the customer portal layout to show less repeated text and truncate long names (#52381)
- Changed the Projects nav item to no longer show a Beta badge (#52389)
- Changed the Applications sidebar page to list every application in a table instead of a dropdown (#52496)
- Changed Model Hub to match the model catalog layout, with API setup under Quick start and searchable providers
  (#52672)
- Changed customer budget editing to a modal with preset and Custom choices and unified usage tables (#52682)
- Changed customer portal budget navigation to remove duplicated app member and organization budget tables (#52784,
  #53066)
- Changed the login page to show the new LiteLLM logo (#52789)
- Changed the dashboard to follow the system color scheme when no theme is saved (#52792)
- Changed about 120 English Admin UI labels to use one name per concept (#52968)
- Changed settings and catalog page headers to match Virtual Keys, with create and refresh controls below descriptions
  (#53278, #53283, #53284)
- Changed team member defaults to live in a new Member Defaults tab (#53371)
- Changed the key overview to always show inherited team, member and org budgets (#53375)
- Changed Teams and Budgets create buttons to sit above the tabs and made Manage alerts a primary button (#53440)
- Changed the Usage page to open on month-to-date instead of the last seven days (#53457)
- Changed sidebar item "Models + Endpoints" to "Model Management" and shortened three page titles to match the sidebar
  (#53466)
- Changed zh-CN locale to keep acronyms like `USD`, `URL` and `RPM` in English (#53472)
- Changed the virtual key Overview tab, header and loading state, with a new "Can still spend" figure (#53514)
- Removed the decision models announcement banner above the models table (#53202)
- Removed the old username and password login page with the Deprecated banner (#53205)

</details>

<details><summary><b>Lens</b> (17)</summary>

- Added `/lens/login` so a LiteLLM login can sign in to standalone Lens (#53190, #53212, #53213)
- Added forwarding of agent spans to Lens through `POST /v1/traces` with a gateway key (#53285)
- Added dashboard display of the Lens UI served by the connected Lens instead of a pinned copy (#53473)
- Fixed the full gateway sidebar showing on the Lens workspace (#52771)
- Fixed Lens's own analysis calls being sent back to Lens as traces in an endless loop (#53158)
- Fixed Lens merging separate runs of one prompt into a single run when the agent sends no session id (#53186, #53194,
  #53197)
- Fixed requests over 1 MiB reaching Lens with no cost record (#53268)
- Fixed the Lens upgrade notice showing on unconfigured gateways and misleading localhost launch links on hosted ones
  (#53534)
- Fixed Lens dropping the cost record for requests with large tool definitions (#53711)
- Changed the workspace switcher's last entry to open Lens instead of the previous workspace (#52563)
- Changed embedded Lens to the released 0.1.0 UI with compact headers and a hideable activity chart (#53041)
- Changed Lens-connected gateways to send model call traces, including prompts and replies, to Lens (#53042)
- Changed Lens's own calls to be labeled `lens-signals` and removed the `x-lens-internal` header (#53163)
- Changed Lens traces to omit agent harness context such as `AGENTS.md` and status reminders (#53226)
- Changed gateway cost records sent to Lens to omit request and response bodies (#53274)
- Changed the Admin UI Lens page to the Lens 0.2.0 UI with Alerts and Profiles tabs (#53281)
- Changed Lens to show Claude Code's own traces and logs instead of the gateway's records of its calls (#53485)

</details>

<details><summary><b>Deployment</b> (19)</summary>

- Added labels and annotations for the gateway ConfigMap in the Helm chart (#44061)
- Added a `--control-plane` flag to serve the control plane API from the existing image (#49654, #49655, #49656, #49657,
  #49658, #49659, #49660, #49661, #49662, #51762)
- Added a FIPS 140-3 proxy Docker image (#50330)
- Added support for `include_litellm_headers: false` to omit `x-litellm-*` response headers (#52949)
- Fixed `os.environ/` references in config.yaml not resolving in the Rust gateway (#52025)
- Fixed the startup schema drift check never reporting drift when schema updates are disabled (#52435)
- Fixed the Helm migration Job being OOMKilled when the prisma package is not writable, broken since v1.105.1 (#52460)
- Fixed `/health/readiness` and `/key/info` staying on 503 or 500 after a read replica reconnect timed out (#52592)
- Fixed Rust database pool waiting out a long timeout on a refusing Postgres, which delayed readiness after recovery
  (#52617)
- Fixed `<defunct>` zombie processes left behind after startup in the Docker image (#52642)
- Fixed the componentized gateway ignoring the configured Postgres connection cap (#52729)
- Fixed proxy failing to boot on Unix-socket Postgres when the database URL uses `?host=`, broken since v1.108.0
  (#52797)
- Fixed Rust SSE streams being buffered by nginx-style reverse proxies (#53025)
- Fixed migration jobs crashing when `psycopg` cannot load libpq (#53146)
- Changed `fips_mode` to encrypt stored secrets with the FIPS provider's AES-256-GCM (#51429)
- Changed `/health` to stop returning Python stack traces in each unhealthy endpoint's `error` (#52005)
- Changed the Rust proxy to read config booleans and YAML the same way the Python proxy does (#52023)
- Changed `fips_mode` to require a `LITELLM_SALT_KEY` of at least 112 bits to start (#52099)
- Changed the FIPS image to install `cryptography`, `grpcio` and libpq from Chainguard apks (#52997)

</details>

<details><summary><b>SDK</b> (7)</summary>

- Added `aagent_eval_attempt` to run one graded agent evaluation attempt (#53366)
- Added `EvalAgent` to compare custom agents with supported harnesses in one evaluation (#53381)
- Fixed raw text request bodies with lone UTF-16 surrogates failing UTF-8 encoding (#49599)
- Fixed `No module named 'fastapi'` on Messages streaming and cache hits with `pip install litellm` (#52339)
- Fixed `litellm.asystemone` on `litellm_proxy/...` models losing confidence, `decision_id` and proxy cost (#53195)
- Fixed completion routing discarding separate connect, write and pool timeouts (#53391)
- Fixed `e.response.text` being empty on provider errors for SDK callers (#53587)

</details>

<details><summary><b>Performance</b> (14)</summary>

- Added native Rust gateway answers on `/v1/messages` for the master key and plain virtual keys with
  `LITELLM_RUST_FIRST` (#52813)
- Added native Rust gateway rate limiting for keys with `rpm_limit`, `tpm_limit` and `max_parallel_requests` (#52839)
- Added native Rust gateway support for `dynamic_rate_limiter_v3` model capacity sharing (#53015)
- Added native Rust gateway reads of virtual keys through the shared auth cache (#53332)
- Added native Rust gateway handling of virtual keys that have a `models` list (#53333)
- Fixed request stalls during config reloads when the credentials table is large (#52305)
- Fixed every proxy worker opening six extra Postgres connections at boot (#52378)
- Fixed worker memory growing after failed calls with large request bodies (#52600)
- Improved restricted end-user registry refreshes so they no longer scan unrestricted users every minute (#51772)
- Improved CPU use on long prompts by caching token counts per tokenizer (#51904)
- Improved OpenAI-compatible chat streaming speed by decoding each chunk once (#51905)
- Improved request overhead by reducing frequent auto-router recovery queries when there are no observations (#52523)
- Improved memory use by no longer keeping a second full copy of large responses such as generated images (#52524)
- Improved inference latency by caching customer app definition lookups instead of querying Postgres per request
  (#52688)

</details>

<details><summary><b>Other</b> (14)</summary>

- Added opt-in to skip redundant reverse shadow evaluations on the same model group (#52192)
- Added optional rubric grades to shadow evaluations, with APIs to start rubric evaluations and read grade distributions
  (#52321)
- Added startup and shutdown hooks for custom callbacks that run during the proxy lifespan (#52908)
- Fixed the lite codex catalog dropping configured service tiers and display names (#49422)
- Fixed Decisions API calls failing with `litellm_proxy/...` models or when `litellm.use_litellm_proxy` is on (#51611)
- Fixed dict-subclass inputs such as addict `Dict` OCR documents being read as empty on the Rust path (#51812)
- Fixed Skills Hub losing legacy source and metadata on partial edits and ZIP replacement (#51977)
- Fixed priority limiter counting cache-read tokens, which caused 429s about 10x too early (#52209)
- Fixed native gateway routes answering with the provider's model name instead of the requested `model` (#52428)
- Fixed decisions answers being matched to questions by position instead of by name (#52597)
- Fixed native gateway answering requests that only the Python proxy supports (#52790)
- Fixed 400 on `/v1/decisions` for OpenAI `input_json` content parts (#52805)
- Fixed 500 on `GET /audit` and `GET /audit/{id}` for update rows saved before the earlier write fix (#53305)
- Fixed OAuth pass-through routes rejecting `client_id` in authorization URLs, broken since v1.110.1 (#53379)

</details>

---

Backport #53942 · Backport #53960 · Backport #54018 · Backport #54085 · Backport #55008 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.111.1...v1.112.0)

## Add-on changes

- Use the `app_config` map type (replaces `addon_config`); requires Supervisor >= 2026.07.1

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.111.1
```

Same command for the `docker.io/litellm/litellm` image

## What's new in 1.111.1

3 PRs. 1 fixed. No action needed to upgrade

### Changes

- **Cost tracking and pricing:** Fixed failed requests being recorded as zero-cost rows in spend logs and daily usage
  (#54608) <sup>Also in [1.108.21](https://github.com/BerriAI/litellm/releases/tag/v1.108.21)</sup>

---

Backport #54993 · Backport #55005 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.111.0...v1.111.1)

## Verify Docker Image Signature

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.111.0
```

## What's Changed

- test(integration): follow cached prepared statements in the held statement relay by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50651
- feat(proxy): add OpenSearch index pass-through with per-key read/write grants by @quietjules in
  https://github.com/BerriAI/litellm/pull/50573
- test(e2e): repin the Together reasoning replay backend to MiniMax-M3.1-Flash by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50601
- fix(proxy): build plugin session claims from FIPS provider services in fips_mode by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50544
- feat(anthropic): add claude-fable-5-2 and its Claude Platform on AWS mirror by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50715
- feat(cost-map): rolling registry update (Anthropic and Bedrock Fable 5.2, Azure realtime cache, Vertex, Friendli) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50707
- fix(proxy): show committed spend in the remaining budget gauges by @zoveki in
  https://github.com/BerriAI/litellm/pull/49199
- feat(azure): add azure_ai/claude-fable-5-2 and claude-fable-5-2-fast from the Foundry Claude page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50723
- build(ui): fail lint on hardcoded English in dashboard JSX by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50593
- fix(prompt_templates): keep moved private helpers importable from common_utils by @zoveki in
  https://github.com/BerriAI/litellm/pull/50721
- perf(router): look up host step answers by id instead of scanning every candidate by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50704
- feat(cost-map): add Claude Fable 5.2 on Vertex AI and repoint claude-fable-latest by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50713
- test(integration): cover claude-fable-5-2 capability flags and prompt-cache pricing on the scripted Anthropic upstream
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/50722
- fix(cost)!: bill transcriptions by the seconds the provider reports by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50727
- fix(logging): bill a refused response the router falls back from by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50735
- fix(audio): measure duration for PathLike multipart tuple contents by @raunakpandey1 in
  https://github.com/BerriAI/litellm/pull/49806
- feat(auth): grant access groups through principal attribute rules by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/50455
- fix(minimax): forward reasoning_effort instead of dropping it by @jeevan1098 in
  https://github.com/BerriAI/litellm/pull/49583
- fix(ollama_chat): give each streamed tool call its own index by @tedswinyar in
  https://github.com/BerriAI/litellm/pull/49183
- fix(redis): accept a bare service account email for GCP Memorystore IAM by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50676
- fix(rust): install the rustls crypto provider at the Python host boundary by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50502
- feat(cost-map): add GovCloud regional rows for Bedrock Claude Fable 5.2 and Mythos 5.2 by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/50746
- fix(bedrock): answer 400, not 500, for malformed count-tokens requests by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50708
- feat(router): let deployments declare a shared encrypted content boundary by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50750
- test(integration): cover claude-fable-5-2 capability flags and prompt-cache pricing on Vertex AI and Bedrock Converse
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/50742
- fix(proxy): fail-closed budget enforcement returns 403 naming /team/member_add for a team user with no membership row
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/50603
- fix(complexity_router): keep Claude Code subagent and side-request traffic off other agents' tier pins by
  @joshua-berri in https://github.com/BerriAI/litellm/pull/50741
- test(audio): bill reported transcription seconds for measurable uploads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50767
- chore(cost-map): add openai gpt-6-cyber long context prices from the pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50770
- feat(proxy): let a key's logging entry reference a proxy credential by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/50572
- fix(messages): let proxy /v1/messages requests run on the rust path by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50335
- fix(messages): log native messages success once, after the proxy releases it by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50420
- fix(messages): log native messages request fields like python by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50421
- fix(messages): pass non-message bodies through and refuse non-string headers as bad requests by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50422
- fix(rust): run native async calls through python's async wrapper steps by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50423
- fix(messages): raise native messages failures as python's errors by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50424
- fix(messages): bill a native stream the client abandoned like python by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50425
- fix(messages): write the native unary cache entry after the router stamps it like python by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50426
- test(integration): assert response ids stay scoped to their minting key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50703
- chore(cost-map): add github_copilot/claude-fable-5.2 from the Copilot models-and-pricing table by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50775
- test(integration): assert team model visibility follows caller scope by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50772
- fix(cost-map): price wandb DeepSeek-V4.1-Flash-1017 from the CoreWeave Forge listing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50776
- fix(proxy): write SpendLogs failure rows for config-defined pass-through endpoints by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41831
- test(integration): repair tests that merged changes left stale by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50782
- fix(router): merge default metadata under the request's instead of replacing it by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50700
- fix(anthropic-messages): apply additional_drop_params before the unsupported param checks by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50753
- fix(router): honor request fallbacks in the mid-stream continuation check by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50260
- fix(router): let a retry leave a pinned deployment after a retryable failure by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50769
- test(integration): drop the empty-string n case from the Gemini long decode test by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50796
- feat(rust): add litellm-s3 crate, AwsCredentialsProvider and cost map fetch by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50547
- refactor(model-cost): move the cost map inputs, fetch and register_model overlay into Rust by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50501
- fix(prometheus): record litellm_overhead_latency_metric for streams, stamp plus the proxy's first-chunk work by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/49920
- fix(accounting): keep delivering spend when another worker's maintenance lock is orphaned by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50774
- fix(sso): read the SSO client secret before the refresh-token DB check by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50773
- test(integration): expect the 400 for a content-less leading system on Mantle count_tokens after #50708 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50820
- fix(proxy): serve Codex its own Bedrock catalog entries for Bedrock deployments by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50743
- feat(usage): split customer spend by the key's current team by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/50764
- fix(proxy): list images in the Codex catalog only for models known to read them by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50738
- fix(hosted_vllm): omit empty tools list from chat requests by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/50812
- feat(proxy): log keys and teams still on the deprecated empty models defaults at boot by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50720
- fix(router): count a Responses WebSocket turn's tokens before the next turn is admitted by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/50730
- chore(cost-map): add the openai gpt-image-2 shutdown date from the deprecations page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50829
- chore(cost-map): add together_ai/elorian-labs/glimpse-1.0 from the Together models API by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/50830
- fix(proxy)!: return managed file ids from rag ingest and use team credentials on vector store file routes by @tavren27
  in https://github.com/BerriAI/litellm/pull/50459
- test(decisions): ignore Ollama model-info calls in the decoy check by @moe-berri in
  https://github.com/BerriAI/litellm/pull/50827
- fix(complexity_router): hold the default model for a user_turn ask whose classifier failed by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50793
- test: update the spend tests that still expected the pre-ledger accounting queues by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50814
- feat(budgets): add per-model tpm and rpm limit maps to budgets and customers by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50797
- fix(ui): keep the credential action menu open when the models page re-renders by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50845
- fix(transcription): stop billing a FLAC with no sample count as 576 trillion seconds by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50842
- fix: make scheduled key, user, and team spend resets idempotent by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50298
- feat(cost-map): add meta/muse-ember-1.0 with long-context rates from the Meta pricing page by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50847
- test(accounting): assert spend is delivered under another leader's maintenance lock by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50843
- fix(proxy): send the whole Codex model catalog to Codex 0.166.0-alpha.1 and newer by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50736
- fix(proxy): let the OS assign Prisma engine ports by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50850
- fix(ui): keep the request log model cell to one model by @Bytechoreographer in
  https://github.com/BerriAI/litellm/pull/49619
- test(integration): empty the shared client cache before the tier pin batch test by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50854
- feat(cost-map): rolling registry update (claude-mythos-5-2, Azure Mythos 5.2, Friendli GLM-5.1 date, GovCloud Fable
  5.2 token counting) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50777
- fix(proxy): bill an OpenAI pass-through background response once across repeated reads by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50841
- feat(cost-map): add gemini/gemini-4-carbon from the Gemini API pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50931
- fix(redis): free each request's Redis batch scope once the request ends by @emerzon in
  https://github.com/BerriAI/litellm/pull/50751
- fix(openai): download PDF URLs off the event loop and transform async chat messages once by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/49176
- feat(cost-map): add vertex_ai/gemini-4-carbon and gemini-4-carbon-cyber-permissive from the Vertex pricing page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50942
- refactor: clean up fresh tech debt in stream cost flag, masked httpx error and encrypted reasoning helpers by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/50617
- fix(proxy): open the Logs drawer by request_id without scanning for litellm_call_id by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50789
- fix(cost-map): give the Gemini 4 Carbon rows the shared Gemini 3 search free tier by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50951
- perf(streaming): reuse the upstream choice for plain litellm HTTP-handler stream chunks by @quietjules in
  https://github.com/BerriAI/litellm/pull/50786
- fix(responses): replay Claude tool search on follow-up turns by @zoveki in
  https://github.com/BerriAI/litellm/pull/50821
- feat(rate-limit): enforce per-customer per-model tpm and rpm limits in the v3 limiter by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50857
- test(cost): sync vertex 3.1 pro price fields and bedrock converse usage shapes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50956
- fix(decisions): keep box questions on a deployment when a same-model sibling turns them off by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50724
- feat: add claude mythos 5.2 to vertex ai cost map by @kerry-berri in https://github.com/BerriAI/litellm/pull/50940
- fix(router): hold the registry lock across router-core writes and mirror reads by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50933
- test(budgets): expect per-model tpm and rpm limits in budget info by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50967
- feat(ui): customer portal (beta) surfacing the existing customer endpoints and customer usage by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50807
- feat(customers): reject unknown fields on /customer/new and /customer/update instead of dropping them by @kerry-berri
  in https://github.com/BerriAI/litellm/pull/50965
- fix(proxy): send a prompt-only call_endpoint token count to every provider count API by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50783
- test(integration): cap the OAuth metadata lookup in the mixed capabilities subscription case by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50867
- fix(mcp): accept comma-separated vendor scope grants on the connect check by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/50717
- fix(cost-map): give the Gemini 4 Argon rows the shared Gemini 3 search free tier by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50959
- test(http2): drain client traffic after sending GOAWAY by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50972
- fix(responses): keep unset-effort gpt-5.4/5.5 tool calls on chat completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50968
- fix(cost-map): mark the azure_ai Claude rows that bill web search as supporting it by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50960
- test(integration): recognize the model list's lock in the held write helper by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50974
- test(anthropic): scope structured output captures to inference routes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50983
- feat(proxy): let teams use their own allowed S3 buckets for batch files by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50571
- fix(router): let an explicit routing tag outrank the encrypted content pin by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50975
- feat(cost): bill batch cached image input tokens for OpenAI image models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50997
- fix: audit registry metadata for Together, Mistral, Fireworks, Azure AI and Copilot by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51003
- fix(cost-map): sync together_ai together/Tev1-4B-experimental input price with /v1/models by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51013
- chore(cost-map): add github_copilot/gemini-4-carbon from the Copilot changelog launch post by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51012
- fix(proxy)!: reject client-supplied Vertex location and project unless the admin opts in by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/47028
- fix(router): sync responses() applies the Router's num_retries and fallbacks by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51011
- feat(spend): report guardrail spend separately in daily activity by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51010
- fix(tool_choice): accept the Responses API's flat allowed_tools layout on chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50467
- test(integration): keep owned test peers off ephemeral ports by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51019
- fix(bedrock): forward x-pass- headers on the /bedrock/model pass-through routes by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/50728
- fix(proxy): send the streamed Responses fallback metadata as a typed Responses event by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50804
- fix(proxy): recheck missing users when resolving session grants by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51030
- feat(cli): connect a per-user GitHub Copilot credential from the command line by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50863
- fix(responses): keep the namespace == name shape for deferred top-level tools by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50602
- chore(cost-map): add fal_ai image and video rows priced from the fal.ai model pages (first fal-ai sync) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51035
- fix(vertex_ai): bill gemini image edits by token usage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51038
- feat(search): add Microsoft Web IQ provider by @giladk1221 in https://github.com/BerriAI/litellm/pull/50883
- fix(otel): serialize pydantic Message objects in langfuse_otel, weave_otel and langtrace by @taxfree-python in
  https://github.com/BerriAI/litellm/pull/46845
- perf(spend): narrow user and team spend log reads to the owner's api_keys so the (api_key, startTime) index is used by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/51026
- fix(mcp): challenge a single-server listing whose credential the upstream rejected by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/50389
- fix(ci): install tzdata so zoneinfo tests pass on runners without legacy tz aliases by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51057
- fix(guardrails/rubrik): moderate text-completion prompts and forward rac_agent_id by @seph-barker in
  https://github.com/BerriAI/litellm/pull/49912
- fix(model-prices): use current Hy4 promotional rates by @moe-berri in https://github.com/BerriAI/litellm/pull/51072
- fix(proxy): allow management_routes keys to call PATCH /model/{model_id}/update by @nurlanmnn in
  https://github.com/BerriAI/litellm/pull/50979
- fix(proxy): drop the beta label from the /v1/messages swagger tags by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51046
- fix(router): re-check and reserve per-model rate limits on fallback targets by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50994
- chore(cost-map): add 61 fal_ai image and video rows priced from the fal.ai model pages (second fal-ai sync) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51077
- feat(auto_router): report a session's whole spend and name why savings stay unestimated by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51066
- chore(pricing): sync replicate model prices from replicate.com model pages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51067
- chore(databricks): add claude-fable-5-2, date glm-5-2 retirement and fix llama-3-1-8b context from the
  supported-models page by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51076
- refactor(rust_bridge): route every Rust-to-Python call through host modules by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50822
- fix(spend): write a background response's settling read in-process when the spend collector is on by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50957
- fix(proxy): judge the zero-cost budget waiver by the model a key or team alias serves by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51058
- feat(docker)!: one shipped image, one entrypoint beside the Dockerfile, one compose file by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43332
- feat(anthropic): forward message threads on native /v1/messages by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50976
- fix(router): send managed batch uploads to batch deployments when a chat deployment has a lower order by @mika-lt in
  https://github.com/BerriAI/litellm/pull/50971
- fix(rate-limit): settle a fallback's tokens on the model group that served it by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51082
- fix(proxy): keep the upgrade notice off the request path and count area-labelled release notes by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51027
- fix(vertex_ai): bill gemini image text, thinking and priority tokens at their own rates by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/51017
- test(spend): expect token billing for Vertex image edits with usage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51109
- fix(reasoning): log the GPT-5 reasoning_effort drop warning only when the provider gets no effort by @paveln83 in
  https://github.com/BerriAI/litellm/pull/50995
- test(mcp): read the comma grant through real credential storage by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51065
- fix(proxy): keep a request's cache opt-in when its key has cache metadata by @quietjules in
  https://github.com/BerriAI/litellm/pull/50999
- feat(replicate): add google/gemini-4-carbon from the Replicate model page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51125
- fix(mcp)!: forward the LiteLLM key when the admin configures it by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50604
- feat(azure): add azure_ai/mistral-large-4-latest from the Azure Models API, priced from Mistral's model page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51047
- ci(image-scan): build Rust with a fast ci cargo profile instead of fat-LTO release by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51075
- test(unit): deflake db metrics spans and drain timeout tests, split proxy-infra shard by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51078
- chore(cost-map): add 3 fal_ai rows priced from the fal pricing API and model page (third fal-ai sync) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51126
- fix(bedrock): govcloud eol dates from the lifecycle table, gpt-5.6 cyber govcloud mantle row and daybreak blue input
  limit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51095
- feat(helm): single chart with monolith mode and shared image, remove litellm-helm by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43330
- feat(terraform): run every AWS and GCP workload from the one litellm image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43358
- fix(spend): keep empty-key rows in owner-scoped spend log reads by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51127
- fix(proxy): list callable ids for partial aliases over a catch-all deployment by @quietjules in
  https://github.com/BerriAI/litellm/pull/50963
- test(providers): preserve unspecified Gemini image output modality by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51149
- test(spend): expect token billing for Vertex image edits by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51148
- fix(gemini): batch and flex tier fields the -latest alias rows were missing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51150
- fix(spend): keep free response reads and cancels off the creation spend row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51110
- fix(proxy): add tzdata to the proxy extra so a legacy TZ doesn't stop startup by @satwik-bankapur in
  https://github.com/BerriAI/litellm/pull/49914
- fix(tls)!: exclude RSA key exchange and ChaCha20 from the outbound cipher list in FIPS mode by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50671
- fix(vertex): drop floor-only retirement dates, veo 3.1 successor and gemini token limits from the Vertex model pages
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51180
- docs(security): updated mailinglist and vdp in security.md by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/51199
- chore(cost-map): rolling registry PR, fal_ai rows, databricks gemini-4-carbon, deepinfra and bedrock tier prices by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51193
- fix(router): preserve held tiers for OpenCode subagent results by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51176
- refactor: clean up fresh tech debt in rubrik, passthrough headers and plugin mode comments by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51163
- test(security): expect the async release check on offline mode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51213
- fix(management): keep classifier deployments serving during reloads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51111
- chore(cost-map): add 24 runwayml models and correct seedance2 and eleven_multilingual_v2 rates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51216
- fix(azure): use supported API versions for Responses requests by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51116
- feat(proxy): count a rate-limit fallback in x-litellm-attempted-fallbacks and name it in x-litellm-fallback-reason by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/51138
- refactor(proxy): let the gunicorn server take a private listener by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50871
- feat(proxy): supervise the opt-in Rust forwarding server by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49606
- fix(streaming): report zero cost for explicitly free calls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51093
- feat(gemini): file-backed batch jobs on /v1/batches with output download and spend tracking by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51032
- fix(router): map Gemini stream-opening errors by @joshua-berri in https://github.com/BerriAI/litellm/pull/51218
- fix(auth): enforce model access on Google and image URL routes by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51226
- test(integration): fix the baseline accounting and series cap flakes by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51096
- fix(proxy): let /team/delete transactions wait for a pooled connection by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51099
- fix(completion)!: answer 400 for a chat message without a role by @zoveki in
  https://github.com/BerriAI/litellm/pull/51124
- fix(proxy): stream the guardrail block response when the block comes after an SSE keepalive ping by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51114
- feat(otel): let a team or key OTel v2 destination add its own request metadata keys by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50813
- refactor(typing): clear 1141 basedpyright Any errors across 182 files by @quietjules in
  https://github.com/BerriAI/litellm/pull/50711
- fix(proxy): reset a deleted customer's admission spend counter so a re-created one is not refused by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51224
- fix(proxy): answer x-litellm-call-id on every token count response by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51037
- feat(rate-limit): name the limit that rejected a request in a rate_limited_by header on the 429 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51228
- refactor(ui): remove the deprecated Learning Resources sidebar link by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51251
- feat(helm): add scheme and tlsConfig to the gateway ServiceMonitor by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50759
- fix(proxy): name the deployment in stream error alerts on chat, completions, responses and messages by @quietjules in
  https://github.com/BerriAI/litellm/pull/51034
- refactor(ui): remove the deprecated API Reference page by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51246
- test(e2e): remove the secret manager suite by @yuneng-berri in https://github.com/BerriAI/litellm/pull/51241
- fix(bedrock): forward the compact-2026-09-04 compaction param on Invoke /v1/messages by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51223
- fix(fallback): preserve concurrent writes and serve saved configuration by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51245
- chore: remove dead files from the repo root by @yassin-berriai in https://github.com/BerriAI/litellm/pull/50936
- chore: remove cookbook and preserve live assets by @yassin-berriai in https://github.com/BerriAI/litellm/pull/50944
- ci: remove CircleCI by @yassin-berriai in https://github.com/BerriAI/litellm/pull/50950
- security(proxy): stop request body fields from conflicting with admin-set deployment fields by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51254
- test(proxy): make the cancelled supervisor test deterministic by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51258
- fix(responses): keep reasoning item IDs consistent across streaming events by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51243
- feat(guardrails): write guardrail changes to the audit log by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/51118
- fix(llms-types): let the compact-2026-09-04 beta through on bedrock to match the headers config by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51272
- feat(messages): serve anthropic messages on rust only by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51119
- fix(health): log Test Connection spend with the mode's call type and model id by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/50987
- feat(bedrock): search knowledge bases by image and return image hits by @zoveki in
  https://github.com/BerriAI/litellm/pull/51063
- fix(fips): hash MCP advisory-lock keys with SHA-256 in fips_mode and compute the OCI body digest as a security hash by
  @yucheng-berri in https://github.com/BerriAI/litellm/pull/51165
- test(proxy): await background spend counters before asserting by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51249
- chore(databricks): price claude-fable-5-2 from the proprietary pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51232
- feat(azure_ai): support gpt-image edits on Azure AI Foundry by @Bytechoreographer in
  https://github.com/BerriAI/litellm/pull/49650
- fix(proxy): keep a cost settings update from being undone by an in-flight config reload by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/51273
- chore(cost-map): source the fireworks deepseek v4 flash deprecation and name its replacement by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51285
- test(guardrails): expect the content_filter finish on a blocked chat stream by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51281
- fix(llms-types): drop the duplicate compact-2026-09-04 arm that fails rust-lint on main by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51280
- perf(router): list a group's deployments once per registry change on the acompletion path by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50749
- feat(guardrails): add the CollieAi guardrail integration by @collieai-dev in
  https://github.com/BerriAI/litellm/pull/49224
- fix(anthropic_messages): bound the detached pump so it cannot outlive its stream by @nuernber in
  https://github.com/BerriAI/litellm/pull/51268
- fix(auth): allow video retrieval after budget exhaustion by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51227
- fix(proxy): bill anthropic pass-through calls at the deployment's custom price by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51267
- ci(unit): split proxy-infra-root in two, isolate the child-python tests, make its file exclusions take effect by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/51316
- fix(gemini): attribute /gemini batchGenerateContent batches to the calling key by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51279
- ci(unit): deselect test_unit_test_proxy_hooks from the q-z shard it matches, pin the dead proxy-infra-root codecov
  flag by @kerry-berri in https://github.com/BerriAI/litellm/pull/51324
- test(integration): remove the openapi docs gate detached worktree test that cannot run offline by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51300
- feat(gemini): add gemini-decision-1, the Decisions API model priced at $0.10 per 1M input tokens by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51215
- feat(proxy): run spend log cleanup from a DB-backed scheduled job table by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/50131
- feat(ui): add Activity tabs to resource details by @moe-berri in https://github.com/BerriAI/litellm/pull/50630
- feat(alerts): add persisted alerts and status APIs by @moe-berri in https://github.com/BerriAI/litellm/pull/50658
- feat(alerts): detect daily changes in recorded usage by @moe-berri in https://github.com/BerriAI/litellm/pull/50666
- feat(ui): show performance alerts in the Alerts page by @moe-berri in https://github.com/BerriAI/litellm/pull/51104
- feat(alerts): enable monitoring by default with a five-alert free allowance by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51123
- feat(skills): add admin-only version restore by @tin-berri in https://github.com/BerriAI/litellm/pull/51309
- chore: move config and docs off the repo root by @yassin-berriai in https://github.com/BerriAI/litellm/pull/50966
- feat(gemini): support gemini-decision-1 on /v1/decisions and /v1/systemone by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51220
- fix(proxy): reject unknown guardrail names on key, user, team and project writes by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/51080
- fix(cost-map): drop the duplicate gemini/gemini-decision-1 entry that fails the root unit job on main by @yuneng-berri
  in https://github.com/BerriAI/litellm/pull/51341
- test(providers): expect Rust routing for quiet Messages streams by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51346
- test(observability): include CollieAi in guardrail scope settings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51345
- ci(integration): install the Rust gateway and fail forwarded_proxy when Rust is not in front by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51307
- chore: move deployment sources under litellm/deploy by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/50981
- chore: move ui and vscode-extension under litellm and delete docs by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/50992
- chore: move workspace packages under litellm by @yassin-berriai in https://github.com/BerriAI/litellm/pull/51000
- chore: move scripts and runtime sources under litellm by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/51006
- ci: fail when the repo root grows past 15 entries by @yassin-berriai in https://github.com/BerriAI/litellm/pull/51007
- fix(alerts): stop detecting traffic drops by @moe-berri in https://github.com/BerriAI/litellm/pull/51338
- feat(rate-limit): team_model_limit_borrows_idle_capacity_from_other_teams lets a team's model TPM and RPM limits
  borrow idle capacity in the dynamic rate limiter by @kerry-berri in https://github.com/BerriAI/litellm/pull/51328
- fix(fal_ai): give MiniMax H3 Max video endpoints their own resolution profile by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51348
- fix(anthropic): close strict JSON schemas on the Messages to Responses bridge by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51337
- test(providers): expect Rust routing for idle Messages streams by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51364
- feat(rate-limit): team_model_limit_max_borrow_multiple caps how far a team borrows idle model capacity by @kerry-berri
  in https://github.com/BerriAI/litellm/pull/51359
- fix(gemini): add batch and priority image output token prices to gemini/gemini-2.5-flash-image by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51368
- ci: stop PR runs from thrashing the Actions cache and stop smoke compiling from source by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51343
- feat(dynamic_rate_limiter_v3): steer flexible teams to a permitted alternate when their preferred model is saturated
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/51350
- feat(dynamic_rate_limiter_v3): priority_class_share_splits_equally_among_active_teams splits a priority class share
  among the teams active on a model by @kerry-berri in https://github.com/BerriAI/litellm/pull/51366
- fix(rate-limit): hold router fallbacks, nested calls, WebSocket turns and oversized prompts to a borrowing team's
  model share by @kerry-berri in https://github.com/BerriAI/litellm/pull/51367
- feat(model-catalog): read output_cost_per_billable_unit in the rust registry check by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51365
- chore(cost-map): rolling registry audit 2026-11-12, xAI retired image rates, Kling 4, GMI rows and -latest aliases by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51395
- feat(skills): let authors edit and withdraw pending submissions by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51312
- chore(cost-map): add 7 fal_ai rows for seedream 5.5, flux virtual try-on, patina material and vidu templates (fifth
  fal-ai sync) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51407
- feat(replicate): add video generation, image generation and text to speech through the predictions API by @kerry-berri
  in https://github.com/BerriAI/litellm/pull/51360
- feat(mcp): cache upstream tool lists with an admin-set lifetime by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51160
- fix(auth): enforce customer budget rpm/tpm limits under JWT auth by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51405
- feat(fal_ai): add Nano Banana 2.1, bill it from fal billable units, fix google/ routing by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/51410
- fix(messages): name the deployment on a rust stream's transport error by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51358
- fix(token-counter): count Anthropic server tool history by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51334
- feat(ui): add daily model usage to customer pages by @ishaan-j-berri in https://github.com/BerriAI/litellm/pull/51419
- feat(proxy): publish opted-in pass-through endpoints on the Model Hub by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43905
- feat(gemini): add gemini/gemini-4-hydrogen from the Gemini API pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51423
- refactor(ui): remove standalone Model Leaderboard by @moe-berri in https://github.com/BerriAI/litellm/pull/51426
- feat(alerts): add management controls and opt-in daily summaries by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51418
- fix(skills): honor dashboard user and team grants by @tin-berri in https://github.com/BerriAI/litellm/pull/51416
- fix(proxy): fetch blog posts without blocking the event loop by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/51369
- feat(vertex_ai): add vertex_ai/gemini-4-hydrogen from the Vertex pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51432
- test(providers): expect rust for anthropic messages after rust-only cutover by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51351
- fix(spend-logs): mask token-shaped secrets in stored request and resp… by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/48968
- fix(otel): report the provider model in experimental GenAI traces by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51430
- fix(azure): strip GPT-5 routing marker from Responses deployments by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51438
- fix(messages): keep signed empty thinking blocks on rust by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51349
- fix(messages): hand rust only the anthropic metadata user_id by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51355
- fix(anthropic_messages): preserve first-round web search spend logs by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51441
- fix(token-counting): count mid-conversation tool changes by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51447
- test(integration): point database tests at the moved litellm/proxy-extras package by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51453
- fix(otel): distinguish missing usage from prompt estimates on chat failures by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51443
- fix(model_prices): add Azure DeepSeek V4.1 Flash 1017 and two Perplexity Agent API rows by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/51444
- test(messages): expect rust to drop a null thinking signature on retry by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51461
- fix(proxy): refuse blocked and over-limit keys before reading the request body by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51428
- fix(ui): serve navigation payloads under the ui prefix by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50758
- feat(model-catalog): read output_cost_per_video in the rust registry check by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51433
- feat(access-groups): grant vector stores through access groups by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/50290
- fix(openai): point gpt-image-1-mini, gpt-image-1.5 and chatgpt-image-latest at gpt-image-2.6-sunburst as successor by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51475
- fix(ui): remove the Chargebacks page from Customer Portal by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51474
- feat(proxy): customer org, team and member hierarchy with budget templates by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51459
- feat(fal_ai): bill flat per-video fal.ai models with output_cost_per_video by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51225
- feat(cost-map): load LITELLM_MODEL_COST_MAP_URL from gs:// with Google application default credentials by @jesus-berri
  in https://github.com/BerriAI/litellm/pull/51108
- feat(dynamic_rate_limiter_v3): prometheus share, borrowed and throttle metrics per team and model by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51417
- fix(dynamic_rate_limiter_v3): a borrower gets its full share back once the model saturates by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51415
- fix(fal_ai): bill Luma Ray v3.2 videos at fal's 540p default resolution by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51477
- feat(ui): set per-threshold budget alert recipients on virtual keys by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/51061
- fix(embeddings): unwrap extra_body for providers with their own embedding handlers by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51335
- fix(bedrock): send max_tokens and priority in Cohere embedding requests by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51435
- chore: bump litellm-enterprise 0.1.83 -> 0.1.84, litellm-proxy-extras 0.4.114 -> 0.4.115, litellm 1.110.0 -> 1.111.0
  by @yucheng-berri in https://github.com/BerriAI/litellm/pull/51486
- chore(cost-map): point the fireworks deepseek v4 flash successor at deepseek-v4p1-flash by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51478
- fix(cost): preserve Bedrock cross-region pricing for Messages by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51479
- test(image): point admin MCP schema push at /app/litellm/schema.prisma by @maciej-berri in
  https://github.com/BerriAI/litellm/pull/51446
- feat(proxy): add customer usage tracking and drilldowns by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51495
- fix(dynamic_rate_limiter_v3): a capped borrower keeps its cap on its own counter and gets a fresh share at saturation
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/51494
- perf(rust): stop re-serializing the Messages request body in Python logging callbacks by @maciej-berri in
  https://github.com/BerriAI/litellm/pull/51440
- feat(ui): add deployment-wide Aria visibility setting by @tin-berri in https://github.com/BerriAI/litellm/pull/51506
- test(ui): give the skills panel's first render 5s to show the catalog by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51509
- fix(router): validate request fields and ignore scalar fallback overrides by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51502
- feat(ui): show customer organization usage and budget utilization by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51483
- feat(ui): manage customer organizations, teams, and members by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51507
- test: drop the unit tests that flaked on main this week by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51488
- refactor(proxy): name customer member budget columns budget_id and budget_override_id by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51490
- test(security): finish request accounting before changing Vault config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51515
- fix(ui): align customer member budget form with API contract by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51523
- chore(cost-map): add together_ai/thinkingmachines/Inkling-2-Small from the Together models API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51501
- chore(cost-map): add fal_ai/google/gemini-omni-flash/v1.2/upscale priced per second of upscaled video by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51500
- fix(dynamic_rate_limiter_v3): read a model's saturation from Redis so every worker agrees on it by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51519
- test(providers): compare sagemaker embedding bodies exactly and assert caller encoding wins by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51536
- refactor(router): move Redis key construction out of router-core into the stores by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50356
- feat(redis): serve the health checks' deployment states from a native store by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50357
- refactor(router): count the whole router_usage family on the native store by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50862
- feat(redis): serve the router's session pins from a native store by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50870
- refactor(redis): replace the Python RedisBatch with Rust by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51383
- fix(proxy): keep call id, model and key logging on keys refused before the body is read by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51525
- feat(budgets): support annual calendar reset periods by @tin-berri in https://github.com/BerriAI/litellm/pull/51508
- chore(cost-map): add fal_ai/decart/lucy-5b/image-to-video at $0.15 per video from its fal.ai page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51551
- feat(proxy): enforce customer org, team and member budgets and limits on the request path by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51489
- test(observability): identify team datastore spans by team id in otel excluded services matrix by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51554
- fix(langfuse): reserve span capacity for failure usage attributes by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51538
- feat(proxy): register unknown customer members in the aliased organization's default team by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51546
- feat(nace): add Drex Max decisions and inline images by @saruar-dev in https://github.com/BerriAI/litellm/pull/48426
- fix(files): match every spelling of a provider file id in the ownership check by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51498
- feat(proxy): router_settings.fallback_on_saturation walks key and team fallbacks before a model saturates, replacing
  team model_preferences by @kerry-berri in https://github.com/BerriAI/litellm/pull/51439
- fix(openai): point gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro at the GPT-6 models as successor by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51492
- fix(openai): record the successor for the gpt-4o-mini audio and realtime preview snapshots by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51563
- fix(utils): register ollama deployment prices from the built-in catalog without calling the provider by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51561
- fix(proxy): import soundfile lazily in the transcribe logging handler by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51480
- fix(router): enforce access groups for pinned deployments by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51442
- fix(interactions): route Vertex lifecycle calls through the selected deployment by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51511
- fix(interactions): bind Deep Research agents and record their costs by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51517
- fix(databricks): record the November 19 retirement and successor for databricks-gemini-3-6-flash by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51593
- fix(deps): bump soupsieve past GHSA-4j63-6c4x-wfg4 and GHSA-mmhr-3c5m-f64f by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51585
- fix(proxy): preserve team aliases in Responses WebSockets by @brianhong-dev in
  https://github.com/BerriAI/litellm/pull/51380
- fix(cost-map): mark together_ai/elorian-labs/glimpse-1.0 as supporting function calling and structured outputs by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51612
- fix(proxy): enforce settled customer budgets across workers by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51568
- fix(mcp): treat the mcp_all scope as a wildcard any grant covers by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51578
- feat(access-groups): name group vector stores and list them on team info by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51484
- feat(proxy): customer budget rollup, reset on the budget row's window, named templates, team overrides, multi-window
  limits and pause_allow_increase by @ishaan-j-berri in https://github.com/BerriAI/litellm/pull/51582
- feat(proxy): run requests with unknown customer ids untracked instead of refusing them by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51548
- feat(proxy): pick the customer organization's default budget template by name on create and by id on patch by
  @ishaan-j-berri in https://github.com/BerriAI/litellm/pull/51636
- feat(proxy): register an unknown customer organization alias as a new organization charged for the request by
  @ishaan-j-berri in https://github.com/BerriAI/litellm/pull/51637
- fix(proxy): alert on customer org, customer team, and customer member budgets by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51579
- feat(ui): show and pick vector stores for access groups by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51581
- fix(proxy): display customer identity in spend logs by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51596
- fix(fireworks_ai): read fractional sizes like 1p5b in the size bucket fallback by @Abelo9996 in
  https://github.com/BerriAI/litellm/pull/51451
- chore: bump litellm-enterprise 0.1.84 -> 0.1.85, litellm-proxy-extras 0.4.115 -> 0.4.116 by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51643
- feat(customer-portal): complete hierarchy management by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51521
- fix: restore customer budget alerts after hierarchy schema changes by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51645
- fix(proxy): upsert customer orgs and customer members safely by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51607
- test(spend): synchronize concurrent member resets before validation completes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51655
- fix(gemini): move the November 17 shutdown date on TTS and Live preview rows to the dates on the deprecations page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51657
- fix(openai): add gpt-image-2.6 batch prices and drop gpt-5.5-pro long context batch prices by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51647
- fix(huggingface): honor HUGGINGFACE_API_BASE and env endpoints for chat by @Abelo9996 in
  https://github.com/BerriAI/litellm/pull/51449
- fix(budgets): invalidate customer hierarchy caches through stored team IDs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51654
- fix(proxy): register a customer member in a customer org with no default budget by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51660
- fix(ui): show member spend above top models on customer usage page by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51677
- fix(proxy): refuse a key pinned to another customer org before registering an unknown org alias by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51674
- fix(budgets): reset 12months and other long unit spellings on their short form's schedule by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51672
- ci(mcp-deps): build unoptimized in the MCP dependency resolution workflow by @michelligabriele in
  https://github.com/BerriAI/litellm/pull/51684
- test(observability): give K3 the calibrated proxy budget instead of a fixed 300s by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51592
- fix(tests): run the worker-replacement chaos test under strict supervision by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51590
- fix(proxy): /customer/new budgets reset on the same schedule as other budgets by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51689
- fix(vertex_ai): report PDF tokens and cost on Gemini embedContent responses by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51673
- fix(proxy): drop a customer override expiry sent without an override by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51667
- fix(router): prevent Responses fallback from replaying delivered tool calls by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51683
- feat(customer-portal): add free tier limits with Enterprise upgrade path by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51687
- fix(sdk): stop requiring redis to import the Messages streaming path by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51685
- test(security): resolve budget request route identifiers from their own fixtures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51659
- fix(customers): align budget displays with recorded reset windows by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51658
- fix(vertex_ai): send document_ocr, audio_track_extraction and auto_truncate on Gemini embeddings by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51686
- fix(mistral): declare low, medium and high reasoning effort for mistral-large-4 by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51693
- feat(customer-portal): configure budget groups atomically by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51661
- chore(cost-map): add github_copilot/gemini-4-hydrogen from the Copilot changelog launch post by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51696
- fix(ui): make customer org settings tab full width by @tin-berri in https://github.com/BerriAI/litellm/pull/51700
- chore(cost-map): add Soniox v6 and date Soniox, Bedrock Claude and Azure Whisper retirements by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51620
- fix(mcp): route aggregate resources/read to the server that lists the URI by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/51462
- fix(customer-portal): keep existing memberships and scope free tier capacity locks by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51698
- fix(types): build Usage schemas eagerly so parallel first requests cannot race by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51591
- feat(fal_ai): bill fal video clips by duration and resolution by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51679
- fix(proxy): delete a customer team's override budget when the team has no overall budget by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51703
- fix(cache-memory): rebuild the in-memory cache on an exact expiry index by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51388
- feat(ui): let admins control Aria access for internal users by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51641
- test(streaming): make unbuffered Noma secret exposure deterministic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51707
- fix(proxy): retain unwritten rollups after database disconnects by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51706
- fix(docker): refresh Wolfi base to patched glibc by @ishaan-j-berri in https://github.com/BerriAI/litellm/pull/51550
- chore(cost-map): add the 4K output rate to runwayml/seedance2_5 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51697
- fix(bedrock): log and bill Titan embedding replies on the invoke passthrough by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51701
- fix(deps): bump opentelemetry, dnspython and tornado past the Nov 13 advisories so osv-scan passes by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51712
- test(integration): saturate the model before measuring dynamic limiter team share metrics by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51714
- chore(cost-map): move azure_ai claude-haiku-4-5 and claude-opus-4-5 retirement to 2027-03-16 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51716
- feat(ui): add overall customer usage and sortable budgets by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51713
- feat(custom-logger-v2): add types, dispatcher and route callback call sites (step 0) by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51214
- fix(auth): let dashboard sessions use the user's team models by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51663
- fix(proxy): keep a customer budget reset from being undone by a stale hierarchy cache entry by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51694
- fix(spend-logs): make token redaction opt-in by @moe-berri in https://github.com/BerriAI/litellm/pull/51729
- fix(dynamic_rate_limiter_v3): publish a team's share gauges for requests served while the model is idle by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/51709
- fix(helm): route every gateway allowlist path to the gateway in the componentized ingress by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50760
- fix(cost-map): restore backward compatibility after the Rust loader move by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51545
- fix(model-prices): drop Flex prices from Vertex AI Gemini 4 Argon and Hydrogen by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51735
- test(s3_v2): give the slow-sink ramp test a callback limit that outlasts its burst by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51744
- fix: preserve routed prompt generation settings by @joshua-berri in https://github.com/BerriAI/litellm/pull/51702
- fix(proxy): preserve caller metadata on auth failures by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51745
- fix(logging): keep a content-block system prompt in logged messages by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/51699
- refactor(mcp): let the semantic filter take its MCP tool loader as a parameter by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50483
- fix(mcp): scope the gateway sign-in to the servers picked on the connect page by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/50973
- fix(proxy): keep carried end-user spend when a budget reset is retried by @PyExtreme in
  https://github.com/BerriAI/litellm/pull/51143
- test(otel): keep proxy startup out of the per-test timeout in the excluded services matrix by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51759
- fix(bedrock): answer 400 for service tiers Bedrock cannot serve, forward reserved by @quietjules in
  https://github.com/BerriAI/litellm/pull/50516
- feat(model-catalog): read min_billed_input_tokens so cost map rows that set it pass the guard by @quietjules in
  https://github.com/BerriAI/litellm/pull/51128
- fix(gemini): stream TTS audio in delta.audio on chat completions by @mika-lt in
  https://github.com/BerriAI/litellm/pull/51750
- fix(proxy): count tokens with the thinking, effort, and tool_choice that inference sends by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51079
- feat(custom-logger-v2): add the contract for rust callbacks and bind the proxy request scope by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51526
- fix: raise on failed OpenRouter non-streaming completions by @Jeongho0805 in
  https://github.com/BerriAI/litellm/pull/50880
- fix(opencode): stream Go Messages-protocol models through chat completions by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51715
- feat(opensearch): map vector store search filters to k-NN filters and add hybrid search by @zoveki in
  https://github.com/BerriAI/litellm/pull/51131
- fix(cli): let Claude Code renew a --pkce login's key through lite's apiKeyHelper by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51319
- fix(count_tokens): answer 400, not 500, for a message without role or content on Anthropic and Azure AI by @mika-lt in
  https://github.com/BerriAI/litellm/pull/51284
- ci(integration): point the rust gateway install step at litellm/packaging by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51743
- fix(bedrock): send s3:// image, document and video URLs to Converse as S3 sources by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/50577
- fix(mistral): send Magistral reasoning as supported native levels by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51329
- fix(anthropic): restore sync messages streams for OpenAI and Azure by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51305
- test(logging): isolate bridged call recorder per request by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51339
- feat(vertex_ai): label Vertex requests with the caller's key, team, org, and project by @zoveki in
  https://github.com/BerriAI/litellm/pull/50732
- fix(proxy): list key and team aliases on /model_group/info and apply listing callbacks to them by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51754
- fix(azure_ai): send reasoning_effort to Foundry Kimi K3 and keep its reasoning_content by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51747
- fix(gateway): return Claude thinking blocks on chat completions instead of a 500 by @quietjules in
  https://github.com/BerriAI/litellm/pull/51774
- fix(azure): drop the traceback from stream-cut errors sent to clients and alerts by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51760
- fix(vertex_ai): reuse one Google token across RAG Engine searches and cold bursts by @quietjules in
  https://github.com/BerriAI/litellm/pull/51239
- feat(mistral): add native upstream token counting support (#50652) by @yogeshwaran10 in
  https://github.com/BerriAI/litellm/pull/50653
- fix(proxy): honor cancel_on_disconnect on the rerank endpoints by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/51252
- refactor: drop a comprehension suppression and restating comments from new customer hierarchy and v2 callback code by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/51804
- fix(cohere): honor COHERE_API_BASE for embeddings by @zhengqiuyang in https://github.com/BerriAI/litellm/pull/50249
- fix(responses): accept a string or tuple allowed_openai_params on Responses models instead of answering 500 by
  @tavren27 in https://github.com/BerriAI/litellm/pull/51751
- fix(proxy): retrieve and delete a managed file when the request also names a model by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51780
- fix(responses): send cache_control as a prompt_cache_breakpoint on the chat-to-Responses bridge by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51783
- fix(azure): send no api-version on Foundry project /openai/v1 Responses bases by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51767
- feat(custom_llm): let custom providers serve native generateContent by @mika-lt in
  https://github.com/BerriAI/litellm/pull/51083
- fix(logging): send one async success log per sync bridged Responses stream by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51787
- feat(proxy): support budget_limits windows on internal users by @quietjules in
  https://github.com/BerriAI/litellm/pull/51763
- fix(openrouter): suppress empty post-finish choice before usage trailer by @VISHNU0906 in
  https://github.com/BerriAI/litellm/pull/50210
- fix(proxy): count the request's tool_choice on the token count routes by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51133
- fix(proxy): run baggage tag mappings and budget checks on /queue/chat/completions by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51753
- feat(decisions): support Vercel AI Gateway decision models by @mishdotdev in
  https://github.com/BerriAI/litellm/pull/50642
- test(e2e): move audio, realtime, and Langfuse tests off model ids with shutdown dates by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51816
- feat(github_copilot): support GitHub App authentication with PEM upload by @giladk1221 in
  https://github.com/BerriAI/litellm/pull/51427
- fix(together_ai): stop listing retired Together ids by @mika-lt in https://github.com/BerriAI/litellm/pull/51827
- fix(gateway)!: apply a deployment's Messages params and fill model capabilities from the cost map by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51834
- fix(scim): skip groups with no team so a PATCH or PUT still deactivates the user by @mika-lt in
  https://github.com/BerriAI/litellm/pull/51829
- fix(aiohttp): reset the upstream connection when a stream closes early, so aborted Bedrock Invoke streams stop by
  @princejain756 in https://github.com/BerriAI/litellm/pull/50657
- fix(bedrock): map OpenAI vector store search filters to AWS RetrievalFilter by @zoveki in
  https://github.com/BerriAI/litellm/pull/51291
- chore: move LiteLLM's configs and e2e tests off gpt-4o and gpt-4.1 before their 2027-01-14 shutdown by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51800
- test(streaming): assert queued first-error JSON response by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51849
- test(spend): align queued baggage mapping fixtures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51847
- test(configuration): restore isolated gateway launcher imports by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51848
- fix(openai): cap and bill web search rounds on Responses-pinned chat completions by @paveln83 in
  https://github.com/BerriAI/litellm/pull/51802
- feat(proxy): add per-model project batch enqueued token limits by @kirti22jain in
  https://github.com/BerriAI/litellm/pull/51608
- fix(otel): send the Langfuse environment, release and version on OTel v2 by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/51385
- fix(router)!: name the request size when usage-based routing refuses an over-tpm request by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51838
- test(anthropic): expect adaptive thinking temperature dropping under drop_params by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51859
- fix(sdk): stop global model_fallbacks from recursing on every completion call by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/51817
- fix(proxy): stop wildcard aliases over unknown orgs listing every catalog id by @tavren27 in
  https://github.com/BerriAI/litellm/pull/51805
- feat(messages): serve azure ai foundry messages on rust only by @maciej-berri in
  https://github.com/BerriAI/litellm/pull/51721
- feat: email key owners before opted-in virtual keys expire by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/51482
- feat(guardrails): straiker stream_mode, per-phase logging and prompt-block replies by @srik-straiker in
  https://github.com/BerriAI/litellm/pull/51401
- perf(logging): scan opt-in spend-log tokens natively by @moe-berri in https://github.com/BerriAI/litellm/pull/51770
- fix(vertex-ai): send union-root tool schemas as parametersJsonSchema by @quietjules in
  https://github.com/BerriAI/litellm/pull/51835
- fix(proxy): close streams before rebuilding the served output for logging by @maciej-berri in
  https://github.com/BerriAI/litellm/pull/51487
- fix(vertex_ai): resolve correct default max_tokens for versioned claude ids by @hktitof in
  https://github.com/BerriAI/litellm/pull/40376
- feat(s3-log): replace the python s3_v2 logger with a rust callback by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51539
- refactor(router): shape attempt kwargs in router-core by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51644
- feat(db): add the SQLx pool foundation with the writer pool by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49798
- feat(db): add an optional native reader pool with explicit routing by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49804
- feat(db): emit DB service events from native operations by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49810
- feat(db): classify errors and recycle poisoned pools like Prisma by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49801
- feat(db): take the rollup lock_timeout from the caller and keep team lock statements unnamed under PgBouncer by
  @yujonglee-berri in https://github.com/BerriAI/litellm/pull/51549
- ci(unit): cut unit check time with cheaper per-test resets and fewer non-unit tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51864
- feat(otel v2): proxy-level default langfuse_span_scope for key and team destinations by @shivamrawat1 in
  https://github.com/BerriAI/litellm/pull/51726
- test(router): hold the concurrent upsert where its build reads the list back by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51878
- chore(cost-map): add fal_ai seedream v5 pro US edit and text-to-image rows priced per image from their fal.ai pages by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/51881
- chore: bump litellm-enterprise 0.1.85 -> 0.1.86, litellm-proxy-extras 0.4.116 -> 0.4.117 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51876
- test(e2e): run the batch lifecycle with a key that only reaches its own deployment by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51857
- fix(spend): support PostgreSQL 12 delivery migrations by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51868
- fix(packaging): keep the litellm-proxy package version in step with litellm by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51807
- fix(ui): rename Customer Portal to Customer Management by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/51891
- test(database): expect no native pool in proxy lifespan cleanup by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51911
- fix(ui): clarify customer usage periods and preserve date ranges by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51899
- feat(ui): reuse usage spend design for customer teams and members by @tin-berri in
  https://github.com/BerriAI/litellm/pull/51724
- feat(customers): move existing members between teams by @moe-berri in https://github.com/BerriAI/litellm/pull/51913
- feat(customers): search customer members by ID or alias in the Members tab by @kenneth-berri in
  https://github.com/BerriAI/litellm/pull/51896
- test(e2e): drop two batch waits that never finish in time by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51882
- test(integration): record a stack when an owned proxy crashes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/51922
- refactor(s3-log): move the rust-backed s3 logger from s3_v3 to s3_v2 by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51893
- perf(host-python): settle ready async values inline instead of spawning on tokio by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51906
- perf(streaming): extract usage once per chunk when assembling stream usage by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51903
- perf(caching): format dual cache debug logs lazily by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51902
- perf(auth): read token model fields from the class instead of deprecated **fields** by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51901
- refactor(s3-log): move python-compatible helpers into python-compat by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51895
- fix(proxy): join default teams on the team member budget when the team has one by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51728
- fix(proxy): let an exhausted key keep listing models and counting tokens by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51675
- fix(proxy): run the /fal_ai passthrough price gate on the path sent upstream by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51671
- fix(fal_ai): send versioned seedream and flux-pro image models to the endpoint they name by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51668
- fix(replicate): answer malformed video seconds with a 400 and drop non-decimal size digits instead of a 500 by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/51670
- fix(perplexity): bill cached prompt tokens at the cache read rate when the response has no cost by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51669
- fix(vertex_ai): send extra_body fields as predict parameters for BGE embedding models by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51662
- fix(bedrock): put extra_body fields inside modelInput for async-invoke embeddings by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51676
- fix(fal_ai): bill a video request without a resolution at the row's default rate by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51665
- fix(router): stop the rust router keeping every finished request in memory until a full gc by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51888
- fix(customers): keep uncapped customer spend across scheduled budget resets by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51918
- fix(budgets): match window starts to stored millisecond precision by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51921
- fix(ui): default customer usage range to month to date by @moe-berri in https://github.com/BerriAI/litellm/pull/51923
- fix(cost): keep a deployment's per-second video price over the catalog row's flat price by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51688
- feat(dynamic_rate_limiter): customer organizations and keys borrow idle model capacity and split class shares by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/51705
- fix(count_tokens): return 400 for malformed Anthropic server-tool blocks by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51957
- fix(admin-mcp): restore the budget route operation ids the connector pins by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51959
- fix(proxy): hold the logging object weakly in the detached stream failure hook by @kaizen-38 in
  https://github.com/BerriAI/litellm/pull/51318
- fix(responses): retry a stream that breaks before output in its own model group by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51953
- perf(customers): index member team, budget and override lookups by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51961
- feat(customers): sort organizations, teams and members by budget limit by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51924
- chore(lint): flag conditionals with more than 3 boolean clauses via ruff PLR0916 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51964
- refactor(vertex_ai): remove unreachable VertexAIFilesHandler.afile_content by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51966
- fix(router): free a failed rust router call's request without waiting for a full gc by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/51963
- perf(auth): reuse validated models on UserApiKeyCache memory hits by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51912
- fix(proxy): reset members given default team member models on the team's budget window by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51960
- fix(customers): cascade delete large organizations within the transaction timeout by @moe-berri in
  https://github.com/BerriAI/litellm/pull/51969
- feat(budgets): replace the python budget hold and settle engine with a rust engine admitted at auth by
  @narmstrong-berri in https://github.com/BerriAI/litellm/pull/51535
- fix(dynamic_rate_limiter): charge tokens used while the model was idle against a team's class share by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/51952
- feat(messages): serve bedrock invoke messages on rust only by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51330
- fix(proxy): stop team model writes from pulling in proxy-level settings by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51874
- fix(proxy)!: match the sign-in email fallback to the right user by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/51897
- fix(messages): clamp bedrock effort before the drop_params effort gate by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51972
- refactor(proxy): keep the detached stream failure hook state on the logging object by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51962
- feat(fnmatch): add a crate for Python's fnmatchcase glob dialect by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51530
- refactor(auth): decide route rules in Rust by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/51531
- refactor(auth): plan the authentication path in Rust by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/51605
- test: backport stale integration and UI test fixes to rc/1.111.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52111
- fix: backport #52005 to rc/1.111.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/52125
- fix(messages): close high and medium rust messages parity bugs (rc 1.111.0) by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/52115
- fix(messages): load the anthropic beta map only when a filter has a beta to filter (rc 1.111.0) by @maciej-berri in
  https://github.com/BerriAI/litellm/pull/52206
- fix: backport #52169, #52175 and #52102 to rc/1.111.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52186
- chore(deps): backport next 16.4.5 (#52102) to rc/1.111.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52237
- test(integration): stop requiring safeguards calls to wait for the anthropic beta map (rc/1.111.0) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52330
- bump: litellm-proxy-extras 0.4.117 -> 0.4.118 (rc/1.111.0) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52370
- fix(responses): restore GPT-6.2 prompt caching for store:false on 1.111 RC by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/52657
- fix(router): do not retry a Responses stream after an output item reached the client (#52461) [rc/1.111.0] by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/52691
- fix(proxy): backport #52080 to rc/1.111.0, serve a burst of first requests on new customer org aliases by @kerry-berri
  in https://github.com/BerriAI/litellm/pull/52462
- fix: backport #52213, #52313, #52341, #52350 and #52378 to rc/1.111.0 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/52470
- fix(proxy): backport failed-request body release to rc/1.111.0 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/52764
- fix(responses): prevent stream restarts after non-text output (#52616) [rc/1.111.0] by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/52752
- fix(key-management): backport #52838 and #52925 to rc/1.111.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52939
- fix(responses): cache bridged system prompts on stored GPT-6.2 requests (backport #52906 to rc/1.111.0) by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/52914
- test(e2e): allow a 3-token floor and 10% on provider token counts (backport #53023 to rc/1.111.0) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/53024
- chore(release): backport #53171, #53210 to rc/1.111.0 by @kerry-berri in https://github.com/BerriAI/litellm/pull/53206
- fix(proxy): backport audit log fixes to rc/1.111.0 (#50929, #53305) by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/53299
- test: backport #52365, #52815, #53000, #53243 and #53193 to rc/1.111.0 and wait for the Codex MCP server by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/53927
- chore: bump versions on rc/1.111.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/53975
- fix(mcp)!: backport gateway DCR opt-in to 1.111 RC (#53059) by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/53181
- fix(router): fall back by the group a pick was routed to (backport #52510 to rc/1.111.0) by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/53110
- fix(auth): backport #51772 restricted end-user index to rc/1.111.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/54243

## New Contributors

- @raunakpandey1 made their first contribution in https://github.com/BerriAI/litellm/pull/49806
- @tedswinyar made their first contribution in https://github.com/BerriAI/litellm/pull/49183
- @taxfree-python made their first contribution in https://github.com/BerriAI/litellm/pull/46845
- @nurlanmnn made their first contribution in https://github.com/BerriAI/litellm/pull/50979
- @satwik-bankapur made their first contribution in https://github.com/BerriAI/litellm/pull/49914
- @collieai-dev made their first contribution in https://github.com/BerriAI/litellm/pull/49224
- @brianhong-dev made their first contribution in https://github.com/BerriAI/litellm/pull/51380
- @Abelo9996 made their first contribution in https://github.com/BerriAI/litellm/pull/51451
- @zhengqiuyang made their first contribution in https://github.com/BerriAI/litellm/pull/50249
- @VISHNU0906 made their first contribution in https://github.com/BerriAI/litellm/pull/50210
- @mishdotdev made their first contribution in https://github.com/BerriAI/litellm/pull/50642
- @princejain756 made their first contribution in https://github.com/BerriAI/litellm/pull/50657
- @kirti22jain made their first contribution in https://github.com/BerriAI/litellm/pull/51608
- @hktitof made their first contribution in https://github.com/BerriAI/litellm/pull/40376
- @kaizen-38 made their first contribution in https://github.com/BerriAI/litellm/pull/51318

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.110.4...v1.111.0

## Verify Docker Image Signature

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.110.3
```

## What's Changed

- fix(mcp)!: backport gateway DCR opt-in to 1.110 (#53059) by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/53178
- fix(proxy): backport audit log fixes to stable/1.110.x (#50929, #53305) by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/53298
- chore(release): backport #53171, #53210 to stable/1.110.x by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/53207
- fix(router): fall back by the group a pick was routed to (backport #52510 to stable/1.110.x) by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/53109
- chore: bump versions on stable/1.110.x by @yuneng-berri in https://github.com/BerriAI/litellm/pull/54010

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.110.2...v1.110.3

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.110.2
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.110.2

11 PRs. 8 fixed. No action needed to upgrade

### Changes

- **Anthropic:** Fixed `temperature=1` returning 400 on Claude models that removed sampling params on Anthropic, Vertex
  AI and Azure AI, broken since v1.110.0-rc.2 (#52341)
- **Responses API:** Fixed streams retrying after output reached the client, which sent duplicate events and billed
  extra calls (#52461)
- **Responses API:** Fixed streams that fail after reasoning output restarting on a fallback group and sending a second
  response (#52616)
- **Caching:** Fixed GPT-6.2 system prompts missing the prompt cache on `/v1/chat/completions` and `/v1/messages` unless
  `store: false` (#52906) <sup>Also in [1.106.12](https://github.com/BerriAI/litellm/releases/tag/v1.106.12),
  [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13),
  [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)</sup>
- **Cost tracking and pricing:** Fixed forwarded Anthropic credentials on `/v1/messages` ignoring the deployment's
  custom prices, broken since v1.109.0 (#52313)
- **Keys, teams and auth:** Fixed JWT key mappings without `jwt_issuer` taking 5 minutes to apply when
  `litellm_jwtauth.issuers` is set, broken since v1.103.0 (#52350) <sup>Also in
  [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13),
  [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)</sup>
- **Keys, teams and auth:** Fixed `/key/info` letting a key with no user read other userless keys by hash or alias
  (#52838, #52925) <sup>Also in [1.106.12](https://github.com/BerriAI/litellm/releases/tag/v1.106.12),
  [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13),
  [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)</sup>
- **Performance:** Fixed memory growth from every finished request staying in memory until a full GC pass, broken since
  v1.110.0-rc.1 (#51888)

---

Backport #52463 · Backport #52469 · Backport #52690 · Backport #52751 · Backport #52920 · Backport #52938 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.110.1...v1.110.2)

## Verify this release

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.110.1
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.110.1

3 PRs. 1 fixed, 2 changed. No action needed to upgrade

### Changes

- **OpenAI:** Fixed GPT-6.2 prompt caching for system prompts sent to `/v1/chat/completions` or `/v1/messages` with
  `store: false` (#52658)
- **Deployment:** Changed the UI image to slim nginx, which drops `curl` but keeps `wget` and `nc` (#52595)
- **Deployment:** Changed the Docker images to a newer Wolfi base image (#52749)

---

[Full changelog](https://github.com/BerriAI/litellm/compare/v1.110.0...v1.110.1)

## Verify Docker Image Signature

```bash
cosign verify \
  --certificate-identity https://github.com/BerriAI/project-releaser/.github/workflows/release.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/berriai/litellm:v1.110.0
```

## What's Changed

- fix(gemini)!: answer 400 for an unsupported chat audio format, drop it under drop_params by @paveln83 in
  https://github.com/BerriAI/litellm/pull/49423
- fix(router): keep encrypted reasoning when a fallback hops between same-key deployments with no api_base by
  @tessellark in https://github.com/BerriAI/litellm/pull/49396
- fix(anthropic)!: sync the beta header allowlist with what anthropic, vertex_ai, and azure_ai accept by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49409
- fix(responses): serialize sequence_number on every bridged streaming event by @kaust1495 in
  https://github.com/BerriAI/litellm/pull/44944
- fix(proxy): make /update/sso_settings a true PATCH and send only changed SSO fields from the UI by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49527
- test(integration): fix four flaky integration tests by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49554
- fix(anthropic): stream azure_ai natively on an Azure OpenAI host on /v1/messages by @mika-lt in
  https://github.com/BerriAI/litellm/pull/49216
- fix(proxy): check the model in every OpenAI websocket passthrough frame by @zoveki in
  https://github.com/BerriAI/litellm/pull/48979
- fix(proxy): keep provider fields on streamed chat completion chunks by @quietjules in
  https://github.com/BerriAI/litellm/pull/49398
- fix(providers): trim prompt_cache_breakpoint to what each API takes under drop_params by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49064
- fix(bedrock): price Web Search on the GPT-5.4 and later Mantle rows and the GovCloud West Mantle rows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49687
- fix(model-catalog): declare the tool and Responses token count framing keys by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49683
- fix(proxy): count the context_management edits /v1/messages applies on every bridged provider by @tessellark in
  https://github.com/BerriAI/litellm/pull/49234
- fix(fireworks): keep developer items in place for models that accept a later system message by @tessellark in
  https://github.com/BerriAI/litellm/pull/49399
- fix(databricks): join plain text blocks for non-Claude json_object requests by @zoveki in
  https://github.com/BerriAI/litellm/pull/49385
- test(integration): repair stale contract fixtures by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49700
- fix(bedrock)!: give Invoke and Mantle Claude the model's own default max_tokens by @zoveki in
  https://github.com/BerriAI/litellm/pull/49692
- fix(count_tokens): count grok-4-1, grok-4.3 and DeepSeek V4.1 tool requests the way their hosts bill them by @tavren27
  in https://github.com/BerriAI/litellm/pull/49074
- fix(cohere): map Cohere v2 finish_reason on non-streaming chat responses by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49529
- test(integration): align remaining release qualification checks by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49714
- fix(prometheus): retain deployment attribution on proxy failures by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49717
- test(integration): isolate stranger batch authorization from the batch-cost poller by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49522
- fix(mcp): answer 400 for a hosted MCP tool a translated route cannot run, drop it under drop_params by @simonp9 in
  https://github.com/BerriAI/litellm/pull/48931
- feat(hosted_vllm)!: keep vLLM's stop_reason and token_ids on chat choices and stream chunks by @PrabalParihar in
  https://github.com/BerriAI/litellm/pull/48393
- feat(proxy)!: honor model_info.max_input_tokens in the Codex catalog for stock models by @tessellark in
  https://github.com/BerriAI/litellm/pull/49701
- ci: remove workflows whose secrets are dead by @mateo-berri in https://github.com/BerriAI/litellm/pull/49722
- test(integration): repair agent reads and bulk deletion setup by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49719
- test(e2e): share the coding-CLI harness between suites by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49370
- feat(model_info): add supports_continuation capability flag for Gemini long decode continuation by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49500
- fix(spend)!: save streamed /v1/responses spend rows under the encrypted resp_ id the client received by @simonp9 in
  https://github.com/BerriAI/litellm/pull/49493
- fix(cost): add deepgram/streaming/nova-3-medical and update stale Nova-3 streaming rates by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49733
- build(deps): allow huggingface-hub 2.x by @davanstrien in https://github.com/BerriAI/litellm/pull/49056
- fix(proxy): charge budget windows when the cached key or team expired before the request ended by @etiennechabert in
  https://github.com/BerriAI/litellm/pull/47608
- fix(proxy)!: ignore stored general_settings keys no settings API manages by @paveln83 in
  https://github.com/BerriAI/litellm/pull/48967
- fix(bedrock): reserve DeepSeek V3.2 output capacity and date GovCloud West Llama 3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49732
- test(gemini): assert vertex lists on content chunks by @mateo-berri in https://github.com/BerriAI/litellm/pull/49734
- fix(model-catalog): declare the thinking_on_by_default key by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49720
- fix(ui): make the off state of switches visible in light theme by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/49718
- fix(proxy): preserve DB settings during config reload by @mateo-berri in https://github.com/BerriAI/litellm/pull/49735
- refactor(ui): move MCP text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49473
- refactor(ui): move guardrails text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49524
- refactor(ui): move agents and knowledge text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49530
- fix(proxy): log each endpoint's own call type on failed audio, moderation, image, and rerank spend rows by @paveln83
  in https://github.com/BerriAI/litellm/pull/49684
- refactor(ui): move admin and settings text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49546
- fix(mcp): answer bare OPTIONS on MCP routes without running LiteLLM auth by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49497
- fix(managed_files): keep the upload the managed id encodes when two target models share a deployment by @quietjules in
  https://github.com/BerriAI/litellm/pull/49420
- test(integration): look up streamed Responses spend rows by the client-facing id by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49752
- fix(gemini): resend once with the placeholder signature when the other backend rejects a replayed thought signature by
  @tavren27 in https://github.com/BerriAI/litellm/pull/49697
- fix(vertex_ai)!: map Anthropic context overflow errors by @mgeorgaklis in
  https://github.com/BerriAI/litellm/pull/36963
- test(e2e): drive the Codex CLI through LiteLLM, command round trip by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49374
- test(e2e): add Codex file edit, long session and auto-compaction rows through LiteLLM by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49386
- fix(anthropic_endpoints)!: return Anthropic error envelopes on /v1/messages auth failures by @albertoperdomo2 in
  https://github.com/BerriAI/litellm/pull/48466
- feat(anthropic): pick the beta allowlist row per deployment and surface input_transformations by @mika-lt in
  https://github.com/BerriAI/litellm/pull/49689
- fix(bedrock): send native structured output for json_schema on Claude models that cannot force a tool by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49703
- test(integration): repair release qualification timing and labels by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49737
- fix(tool_choice): accept OpenAI allowed_tools on chat completions and flatten it for the Responses bridge by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49043
- fix(cost-map): give the bare gpt-4o, gpt-4o-mini, gpt-4.1 and gpt-4.1-mini aliases their 2027-01-14 shutdown date by
  @zoveki in https://github.com/BerriAI/litellm/pull/49707
- fix(responses)!: authorize and decode comparison response IDs by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49402
- fix(spend): bill web search interception follow-ups once under the outer request by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49762
- fix(vllm): list hosted_vllm wildcard models when the server has no api key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40066
- feat(decisions): add Parallel AI web-grounded decisions by @devin-gupta in
  https://github.com/BerriAI/litellm/pull/49188
- test(messages): add rust vs python messages parity characterization suite by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/49610
- fix(messages): make rust messages copy python messages behaviour by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/49611
- feat(videos): serve custom_provider_map BaseVideoConfig providers on /v1/videos by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49785
- test(bedrock): assert native structured output when the model rejects forced tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49799
- test(spend): expect the Anthropic budget envelope on a broken messages stream by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49800
- fix(router)!: scope context fallback precedence to the requested group by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49779
- docs: preserve author review when updating PR summaries by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49803
- fix(embeddings): honor the caller's timeout on Cohere sync and HuggingFace embedding requests by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/48593
- fix(cost-map): price Mistral Large 4 at its current list price by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49814
- fix(anthropic): send an https PDF image_url to Claude as a document by @tessellark in
  https://github.com/BerriAI/litellm/pull/49708
- feat(realtime)!: support latest OpenAI audio models by @emerzon in https://github.com/BerriAI/litellm/pull/35600
- fix(cache_control)!: keep one deployment's prompt-cache opt-in from reaching siblings on the same model by @tessellark
  in https://github.com/BerriAI/litellm/pull/49685
- fix(bedrock)!: fail a Nova Sonic realtime session whose Bedrock stream drops instead of closing 1000 by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/49170
- fix(azure_ai): keep azure_ad_token out of the request body by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49769
- fix(typesafe): mark jev-latest as answering Box questions now that it points to Jev 1.14 by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/49835
- fix(proxy): let a config license unlock enterprise settings and spell "environment" right in license errors by
  @paveln83 in https://github.com/BerriAI/litellm/pull/49745
- fix(logging): keep the caller's call_type when chat completions are bridged to the Responses API by @zoveki in
  https://github.com/BerriAI/litellm/pull/49710
- fix(anthropic)!: carry prompt_cache_breakpoint to cache_control on chat completions to Claude by @zoveki in
  https://github.com/BerriAI/litellm/pull/49783
- fix(proxy): list slash-less wildcard groups like claude-* on /v1/models and /model/info by @tessellark in
  https://github.com/BerriAI/litellm/pull/49832
- fix(gemini): lower the gemini-3.5-flash-lite batch cache price and date the gemini-2.5-pro and 2.5-flash shutdown by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49871
- fix(vertex-ai): drop batch prices from gemini-robotics-er-2-preview by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49895
- fix(spend): read only the newest rows when paging sessions by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/48886
- fix(model_prices): consolidate verified provider metadata and pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49361
- feat(model-catalog): read successor_model, the provider's recommended replacement for a deprecating row by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/49791
- refactor(ui): move teams, users and orgs text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49484
- fix(proxy): defer optional Prisma imports in SSO settings by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49771
- fix(e2e): restore main qualification across providers and UI by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49763
- fix(proxy): omit cost headers for unpriced responses by @joshua-berri in https://github.com/BerriAI/litellm/pull/49467
- feat(cost-map): record the provider's recommended replacement as successor_model on deprecating rows and report it
  from /model/deprecations by @kerry-berri in https://github.com/BerriAI/litellm/pull/49789
- revert(bedrock): restore STS identity checks before #49763 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49939
- feat(ui): show user names instead of raw ids on detail pages by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/47181
- fix(proxy): cancel /team/spend/by_user in Postgres after 30s by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49922
- fix(rate-limit): estimate embedding image and audio data URIs as media in TPM pre-call checks by @norkelbyte in
  https://github.com/BerriAI/litellm/pull/49831
- feat(model-catalog): read deprecation_source, the provider page or feed a row's deprecation_date was read from by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/49955
- feat(model-catalog): add fedramp_uplift_multiplier by @kerry-berri in https://github.com/BerriAI/litellm/pull/49950
- feat(proxy): add general_settings.fips_mode startup gate by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/48600
- feat(ui): rebuild the command palette on shadcn Command by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49528
- test(mcp): hold the progress test's upstream notification acks until they are dispatched by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/49967
- feat(cost-map): record deprecation_source on every dated row that has a known provider notice by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49968
- chore(blog): refresh the bundled blog posts backup with the latest 50 posts from the docs RSS feed by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49971
- fix(main)!: carry the full per-call price entry on the logging object instead of writing litellm.model_cost by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/49532
- fix(vertex-ai): sync tier prices and retirement floors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49964
- fix(proxy): cancel the Admin UI's raw spend-log reads in Postgres after 30s by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49965
- feat(proxy): configure the request header buffer size by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/49883
- fix(router): keep a deployment's token limits off the shared backend cost map key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/49952
- fix(credentials): preserve stored info when patching credentials by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49919
- feat: add Wally as an OpenAI-compatible provider by @adityabatra072 in https://github.com/BerriAI/litellm/pull/45662
- chore(cost-map): remove the 52 rows whose provider retired them before 2026 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49974
- feat(auth): add link-only JWT mapping and remove route eligibility filtering by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/49956
- fix(bedrock): map token counting on the alias Claude Sonnet 4.5 and Haiku 4.5 rows to bedrock-runtime by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49981
- fix(ui): send only shown SSO fields when editing, and keep env-row SSO values behind a blank stored value by
  @jesus-berri in https://github.com/BerriAI/litellm/pull/49973
- ci: run the OSV scan on rc branches by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49987
- fix(anthropic): answer an upstream Anthropic 529 as 529 overloaded_error on /v1/messages by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/46063
- fix(agentic)!: surface a failed agentic follow-up call instead of the pre-loop tool call by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49227
- feat(ui): rebuild the public AI Hub as a searchable list with a details pane by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49496
- feat(mcp): add an opt-in per-server setting to skip MCP tool output validation by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/49961
- refactor(cache): remove experimental Redis and v2 caches by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50005
- test(spend): give the session pages EXPLAIN double the read transaction spend log reads now use by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49996
- test(responses): keep the background status poller out of the cancel wire test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50002
- fix(cost-map): add successor_model to seven retiring together_ai rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50026
- feat(ui): redesign the dashboard top bar and give Aria its own page by @moe-berri in
  https://github.com/BerriAI/litellm/pull/50009
- feat(skills): upload local skill ZIPs from the dashboard by @tin-berri in
  https://github.com/BerriAI/litellm/pull/50008
- refactor: clean up fresh tech debt in proxy auth reads, chatgpt credential forwarding, messages drop_params reads,
  router context signatures and spend log reads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/46643
- chore(azure): cite ada retirement schedule by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50044
- chore(proxy): use neutral example names for baggage tag mappings by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50011
- chore(cost-map): rolling registry sync for xAI, Fireworks, Azure and Gemini by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50028
- fix(gemini): point gemini-2.5-pro and gemini-2.5-flash at the models Google reroutes them to by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50064
- feat(cost-map): add together_ai/moonshotai/Kimi-K3.1-Pro from the Together models API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50069
- feat(openai): bill gov.api.openai.com FedRAMP endpoint with 1.1x uplift by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49951
- test(e2e): retire the quiet_stack lock and batch the claude_code model registration by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49984
- fix(logging): don't leak redacted reasoning via provider_specific_fields by @alchemicjon in
  https://github.com/BerriAI/litellm/pull/47398
- refactor: replace accounting event scaffolding with SpendLogs projection by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/49843
- test(perf): remove the database_upgrade_5rps e2e case and its harness tests by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50076
- feat(decisions): add EmpirioLabs AI as a decisions provider by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49977
- fix(router): stamp the failed deployment on every endpoint's attempt by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/49941
- refactor(ui): move keys, projects and cost text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49994
- refactor(ui): move logs and usage text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49992
- refactor(ui): move playground and chat text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/49991
- test(integration): poll for the cached JWT rejection sentinel instead of a single Redis read by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50014
- ci: run the OSV scan and unit tests on stable, rc and lts branches by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50086
- feat: update EmpirioLabs models in model_prices_and_context_window.json by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/49980
- fix(proxy): charge a video's provider-reported cost once, on the first poll that sees it completed by @tessellark in
  https://github.com/BerriAI/litellm/pull/49824
- chore(cost-map): add fireworks kimi k3.1 pro serverless pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50095
- fix(guardrails)!: check Anthropic and Responses request tools in tool_permission pre_call by @meryemsakin in
  https://github.com/BerriAI/litellm/pull/41011
- fix(azure)!: answer 401 when Entra rejects the deployment's credential by @zoveki in
  https://github.com/BerriAI/litellm/pull/49863
- feat(cost-map): add baseten Kimi-K3.1-Pro by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50093
- test(observability): reserve sink port throughout outage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50100
- chore(databricks): add retirement successors and kimi-k2-7 retirement date from the Databricks retired models page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50094
- chore(cost-map): openai context fixes, azure gpt-6 flex pricing, bedrock govcloud and gmi rows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50082
- fix(responses): keep the system prompt in input for json_object on the chat to responses bridge by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/49957
- feat(proxy): authenticate billing metrics with a cognito bearer token by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/49852
- test(skills): drop the archive rejection test whose zip-byte ids differ across xdist workers by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50118
- fix(bedrock): remove GovCloud Kimi K3 bedrock_mantle rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50117
- fix(auth): align cloud credential loading and expiry with the Python SDKs by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49589
- test: make three flaky unit tests deterministic by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50114
- ci(unit): stop the full history clone on the db-and-spend shard, fetch the schema merge base by sha by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50120
- fix(bedrock): backfill GovCloud service-tier prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50121
- fix(github_copilot): let per-user connections work with a custom GitHub client ID by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50116
- fix(guardrails): apply guardrail masks to Bedrock InvokeModel Claude requests and replies by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/49947
- fix(cost): bill Batch cached tokens at the Standard cache price when a row has no Batch cache price by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50062
- fix(cost_calculator): keep regional and speed multipliers for per-call custom prices and log the billed per-call entry
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/50063
- chore(cost-map): add openai gpt-image-2.6-sunburst and gpt-image-2.6-flare from the pricing page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50134
- fix(least-busy): reserve the picked deployment so a burst of requests spreads out by @tc3oliver in
  https://github.com/BerriAI/litellm/pull/47484
- fix(proxy): answer an upstream overload with 503 server_is_overloaded on OpenAI routes by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49993
- fix(bedrock): add GovCloud Kimi, Haiku and Grok prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50128
- refactor(ui): move shell, entry and public hub text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50110
- refactor(ui): move models text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50112
- fix(azure): strip output-only reasoning content from Responses input by @qibinjin in
  https://github.com/BerriAI/litellm/pull/50046
- chore(cost-map): add openai batch image output prices from the pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50138
- fix(proxy): treat Postgres restart and shutdown errors as DB unavailable, not poison spend-log rows by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50132
- feat(accounting): add opt-in SpendLogs ledger by @joshua-berri in https://github.com/BerriAI/litellm/pull/49856
- fix(ui): send a team admin's member key edits on the first save by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50007
- fix(nvidia_riva): send the api key exactly once by calling riva over grpc directly by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50140
- fix(ui): let team admins edit models on team service account keys by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49970
- fix(cost_map): fill missing Claude capability fields from the family baseline by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49815
- feat(ui): show model deprecation banner on the models page by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/50080
- test(routing): expect 503 server_is_overloaded for an upstream overload by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50155
- test(providers): expect 503 server_is_overloaded for an upstream overload by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50154
- feat(proxy): add model deprecation alerts with daily requests by key by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50022
- fix(bedrock)!: keep Claude's thinking when response_format json_schema is set by @quietjules in
  https://github.com/BerriAI/litellm/pull/49696
- refactor(proxy)!: drop the unused accounting event tables by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/49923
- chore(cost-map): add together_ai ricursive-ai/Ripple-65B-Preview from the Together models API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50163
- feat(ui)!: redesign public AI Hub as a catalog by @tin-berri in https://github.com/BerriAI/litellm/pull/50153
- feat(alerts): show recommended model provenance and provider notices by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50162
- test(providers): expect 503 server_is_overloaded for an upstream overload on the responses bridge by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50166
- refactor(ui): align Chat with dashboard styling by @moe-berri in https://github.com/BerriAI/litellm/pull/50034
- feat(router): add the Rust router core with the host as its only boundary by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/49513
- test(translation): expect thinking usage fields on Bedrock chat by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50175
- test(translation): expect thinking usage fields on Bedrock messages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50179
- fix(mistral): a named tool_choice is dropped, the model picks any tool by @pasqualtroncone in
  https://github.com/BerriAI/litellm/pull/39737
- test(translation): expect thinking usage fields on Bedrock responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50181
- feat(skills)!: add portable Agent Skills Hub API by @tin-berri in https://github.com/BerriAI/litellm/pull/50159
- feat: email affected owners before model deprecations by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50172
- feat(skills)!: add portable version history by @tin-berri in https://github.com/BerriAI/litellm/pull/50152
- feat(skills)!: add portable submissions and admin review by @tin-berri in
  https://github.com/BerriAI/litellm/pull/50160
- fix(usage): restore per-user spend breakdown on the user aggregated route by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/49464
- feat(skills): add optional manual security scans by @tin-berri in https://github.com/BerriAI/litellm/pull/50194
- feat(skills): show download counts and history by @tin-berri in https://github.com/BerriAI/litellm/pull/50165
- fix(cost-map): add Gemini Flex long prompt prices, Live grounding prices, seven GMI rows and EmpirioLabs page prices
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50208
- feat(accounting)!: make the SpendLogs ledger the default accounting path by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/49872
- test(integration): stop the wire peer from dropping requests whose bytes arrive late by @tessellark in
  https://github.com/BerriAI/litellm/pull/49889
- feat(vertex-ai): add published gemini omni 1.2 flash pricing and limits by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50227
- docs(pr-template): drop the make-me-human-readable tags from the handwritten description by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50183
- fix(github-copilot): send the GitHub token directly instead of exchanging it by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50126
- fix(openai): never send OPENAI_ADMIN_KEY as the bearer token for a deployment without an api_key by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50218
- fix(accounting): keep spend commits working when prometheus_client is not installed by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50230
- refactor(router): delete the python router core by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50178
- feat(gemini): add Omni 1.2 Flash pricing and update video model successors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50229
- feat(gateway): forward HTTP requests to the Python proxy by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49604
- chore(cost-map): rolling registry audit, add gpt-6-cyber, Kimi K3.1 Pro rows, Jina rerankers and capability flags by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50245
- test(skills): assert patch publication and serialize preference writes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50252
- test(usage): assert per-user entity spend and metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50251
- refactor(bedrock): drop the redundant $defs deep copy in tool conversion by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50240
- fix(openai): add gpt-6-cyber max input tokens and the gpt-5.5-cyber-preview shutdown date by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50254
- fix(anthropic): report temperature/top_p as supported only when the model keeps them by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50144
- refactor(ui): move remaining logs and usage text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50146
- refactor(ui): move remaining models text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50147
- refactor(ui): move remaining shell and nav text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50148
- refactor(ui): move remaining keys, teams and agents text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50238
- refactor(ui): move remaining playground, chat and compliance text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50239
- refactor(ui): move remaining Aria and admin text onto i18n by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50242
- fix(zscaler_ai_guard)!: scan only the last user turn on requests by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50139
- docs(pr-template): require rerunnable proof setup and collapsed long output by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50258
- feat(bedrock): add us-gov.xai.grok-4.7 GovCloud pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50288
- fix(bedrock): add GovCloud Grok 4.7 batch prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50291
- test(router): expect no fallback errors header for non-bool include_fallback_errors by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50259
- fix(router): do not cool down a deployment on a 404 from a response id lookup by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50262
- test(copilot): align login guards with direct access tokens by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50285
- feat(interactions): forward continuation_token and type requires_continuation so callers can resume a long decode by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/50151
- fix(router): keep the request's metadata on rust core fallback hop kwargs by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50263
- fix(router): retry a team wildcard under the provider-prefixed name by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50264
- fix(responses): preserve native stream spend on guardrail rejection by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50286
- fix(router): give the rust core's priority scheduler the router's redis cache by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50265
- refactor(ui): move alerts page text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50271
- fix(router): write the prompt caching pin when turn_off_message_logging is on by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50276
- test(router): expect a primary stream's stall to cool its deployment by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50261
- fix(types): define the responses compact call types for during_call guardrails and deployment hooks by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50274
- fix(router-core): read time through the router's clock when routing by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50295
- feat(databricks): add databricks-kimi-k3-1-pro pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50303
- fix(azure): sync model retirement dates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50296
- feat(packaging): build litellm-proxy gateway wheels by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/49605
- feat(skills): add authenticated install and share commands by @tin-berri in
  https://github.com/BerriAI/litellm/pull/50211
- fix(router): let type checkers see the real Router constructor arguments by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50278
- fix(ui): keep chat text sent back to the model in English by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50304
- build(deps): bump @azure/msal-node to 7.x in vscode-extension to clear osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50198
- feat(skills): add sortable Skills Hub catalog and publication audit by @tin-berri in
  https://github.com/BerriAI/litellm/pull/50195
- fix(ui): center the deployment health banner icon on its title by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50302
- fix(users)!: validate custom IDs and reject concurrent duplicate creation by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/49748
- feat(ui): allow custom user IDs in user invitations by @mrinal-berri in https://github.com/BerriAI/litellm/pull/49749
- feat(bedrock): default to native structured output on Opus 5 and Opus 4.8 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50222
- refactor(prompt_templates): move JSON schema helpers out of common_utils into json_schema_utils by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50241
- test(copilot): seed direct access tokens in Copilot wire fixtures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50307
- fix(proxy): probe scrypt instead of MD5 in the fips_mode OpenSSL check by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50305
- feat(ui): add a beta language setting to the account menu by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50309
- fix(router): drop supports_web_search false deployments for Anthropic web_search_* and Gemini googleSearch tools by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/50275
- fix(audio-transcription): keep transcripts out of transcription error messages by @qtim0 in
  https://github.com/BerriAI/litellm/pull/50137
- feat(proxy)!: only let clients pick S3 buckets the admin allowed by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/47496
- feat(redis): rust Redis foundation with no runtime change by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50169
- feat(proxy): give Codex accurate model entries for every model in /v1/models by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49825
- feat(spend-logs): opt-in latest_turn mode that stores only the current turn of stateless requests by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49544
- feat(team): let default_team_params attach access_group_ids to every new team by @jesus-berri in
  https://github.com/BerriAI/litellm/pull/49908
- test(e2e): add a Codex row that calls a local MCP tool on a first and a resumed turn by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/49817
- refactor(ui): move remaining outlier text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50312
- fix(terraform): drop out-of-band deleted litellm_key from state and treat its 404 on delete as gone by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/47877
- chore(cost-map): source fireworks deprecations and replacement models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50334
- feat(ui): set tpm_limit and rpm_limit on tags from the Admin UI by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50314
- test(bedrock_mantle): expect the generic unsupported-param 400 for temperature on fixed-sampling Claude by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50344
- feat(redis): serve the proxy's common Redis call with Rust stores by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50170
- fix(bedrock): forward the per-turn-control beta to Bedrock Invoke by @Scott-Wilson-ZocDoc in
  https://github.com/BerriAI/litellm/pull/43086
- test(e2e): wait for saved MCP credentials before deleting the server by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50366
- fix(vertex_ai): honor vertex_location for the Cloud Text-to-Speech endpoint by @julienparenti in
  https://github.com/BerriAI/litellm/pull/50255
- fix(ui): simplify the collapsed workspace dropdown by @moe-berri in https://github.com/BerriAI/litellm/pull/50369
- fix(ui): support custom model provider logos (#50056) by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50371
- build(deps): bump oauthlib to 4.0.1 and lock filelock 4.2.4 on 3.11+ and 3.20.3 on 3.10 to clear osv-scan by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49204
- feat(proxy): hash UI passwords with PBKDF2 in FIPS mode by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/49874
- fix(proxy): discover models for LiteLLM Gateway wildcard providers by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50374
- build(deps): keep Python 3.10 osv-scan suppressions until 2027-02-01 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50386
- fix(anthropic): default Responses JSON-schema strictness (#50023) by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50375
- fix(anthropic): preserve Azure Responses reasoning replay (#50024) by @ishaan-j-berri in
  https://github.com/BerriAI/litellm/pull/50381
- feat: add OpenRouter-style -latest model aliases for first-party providers by @moe-berri in
  https://github.com/BerriAI/litellm/pull/50315
- fix(bedrock): drop another model's signed thinking when replaying to a non-Claude Converse target by @sidsri14 in
  https://github.com/BerriAI/litellm/pull/50073
- fix(anthropic)!: do not surface server_tool_use as client tool_calls by @JeongCheolLee in
  https://github.com/BerriAI/litellm/pull/48385
- fix(chatgpt): forward text and max_output_tokens to the Codex backend by @alekc in
  https://github.com/BerriAI/litellm/pull/38086
- chore(cost-map): add the openai o1 deprecation source from the deprecations page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50402
- fix(model-map): add verified Mistral retirement dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50294
- fix(proxy): stop /tag/update 500 when the body carries the tag's budget_id by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50324
- test(cost): sync Azure GPT flex price fields for gpt-6-astra, gpt-6-luna and gpt-6.1-sol by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/50410
- feat(bedrock): default to native structured output on Opus 5.5, Fable 5.1, Sonnet 5 and Haiku 5.5 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50221
- test(spend): drive the TTL-preserving token increment through the native counter increments by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50418
- fix(responses): map streamed flex_unavailable errors to 429 not 500 by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50336
- feat(router-core): derive serialize on router events by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50416
- chore: remove paragraph-ending period restriction by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50419
- fix(gemini): correct Embedding 2 Preview shutdown date by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50429
- feat(tags): reset a tag's spend through /tag/update by @kerry-berri in https://github.com/BerriAI/litellm/pull/50323
- feat(model-hub): show each deployment's full prices in the model hub by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50145
- fix(azure): sync speech retirement dates and sources by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50430
- test(bedrock): expect native output on Opus 4.8 profiles after #50222 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50343
- feat(proxy): mixed Codex model picker and LiteLLM routing on native codex routes by @simonp9 in
  https://github.com/BerriAI/litellm/pull/49408
- fix(router): count embedding batches per input in pre-call checks by @chuckiihub in
  https://github.com/BerriAI/litellm/pull/49851
- chore: bump litellm-enterprise 0.1.81 -> 0.1.83, litellm-proxy-extras 0.4.112 -> 0.4.114, litellm 1.109.0 -> 1.110.0
  by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50437
- chore(model_prices): rolling registry audit 2026-11-06 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50436
- feat(router): add the Switchyard stage router as an auto router strategy by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50407
- fix(ui): stop parsing formatted dates and spend back into values by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50350
- feat(guardrails): add mcp_block_behavior to raise 400 on MCP tool blocks by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50284
- fix(router): pin /v1/responses requests for prompt caching affinity by @tessellark in
  https://github.com/BerriAI/litellm/pull/50321
- fix(bedrock): run realtime guardrails on Nova Sonic sessions by @tavren27 in
  https://github.com/BerriAI/litellm/pull/49833
- refactor(typing): clear about 1,100 basedpyright Any errors across 303 files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49986
- feat(proxy): serve Codex its own release's model catalog, fetched from GitHub by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50318
- fix(cost-map): jais-30b-chat and jais-13b-chat prices were per 1K tokens by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50452
- fix(usage): keep spend when metadata lookups hit database failures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50253
- fix(guardrails): stop model-level post_call guardrails from checking a proxy response twice by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50300
- fix(otel): seed request metadata baggage for team-only OTel v2 destinations by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/50373
- test(e2e): follow the Aria sidebar move and the Skills Hub rename in UI specs by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50453
- feat(ui): format dashboard numbers, money and dates through i18next by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50443
- fix(gemini): sync documented model successors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50468
- fix(bedrock): sync published Kimi K3.1 Highspeed prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50451
- test(routing): expect /v1/responses to pin the served deployment for an hour after #50321 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50474
- fix(baseten): sync Kimi K3.1 Pro output limit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50477
- fix(wandb): sync CoreWeave Forge prices and add DeepSeek V4.1-Flash-1017 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50476
- feat(videos): add first-class OpenRouter video request fields by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50319
- fix(bedrock): forward Codex agent messages that carry encrypted content intact by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50457
- feat(xai): bill image calls from cost_in_usd_ticks and add grok-imagine-image-2.0 resolution prices by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50481
- fix(xai): honor deployment input_cost_per_pixel for xAI image costs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50490
- fix(router): record retries and fallback hops past a request's first logged failure by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50445
- feat(spend-logs): turn off prompt storage per key or team by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/50135
- fix(proxy)!: preserve Responses SSE event framing by @HootRock in https://github.com/BerriAI/litellm/pull/47980
- feat(azure_ai): add cohere-rerank-v5-pro and -fast from the Azure retail price feed by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50499
- fix(caching): don't cache or replay a reply that has no output by @PyExtreme in
  https://github.com/BerriAI/litellm/pull/50057
- fix(gemini): add Gemini 2.5 Pro flex cache price above 200k tokens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50480
- fix(azure): align chat-latest retirement metadata with its documented alias by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50509
- fix(vertex_ai): authenticate Vertex AI pass-through requests once by @quietjules in
  https://github.com/BerriAI/litellm/pull/48942
- fix(redis): share one native circuit breaker between RedisCache and the Rust stores by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/50473
- fix(azure): add data zone rows for gpt-realtime-2.1, gpt-realtime-2.1-mini and gpt-realtime-1.5 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50519
- fix(anthropic): preserve streamed tool argument fragments verbatim by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50470
- fix(vertex_ai): return 400 instead of 500 when Gemini image edit has no image by @MukeshK17 in
  https://github.com/BerriAI/litellm/pull/50244
- refactor: declare each lazy litellm attribute once and resolve them through one function by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50523
- fix(cost-map): sync OpenAI fine-tune and Codestral 2405 shutdown dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50529
- fix(utils): drop Anthropic-only output_config under drop_params on providers that do not read it by @ryan-crabbe-berri
  in https://github.com/BerriAI/litellm/pull/50542
- feat(cost-map): read alias_of pointer rows in the catalog and the loader by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50512
- feat(cost-map): add moonshot/kimi-k3.1-pro-highspeed pricing (#50521) by @thinhnx128 in
  https://github.com/BerriAI/litellm/pull/50538
- refactor: read lazy attributes with getattr instead of a TypedDict wrapper by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/50543
- fix(chatgpt): round-trip encrypted reasoning through /v1/messages by @Hugo-DDT in
  https://github.com/BerriAI/litellm/pull/49076
- feat(cost-map): move -latest model aliases into the cost map by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50491
- fix(cost-map): update Together Qwen3.7-Max pricing and add Rnj-1 Instruct by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50548
- feat(guardrails): add prebuilt credential patterns for OpenAI, Anthropic, and Gemini by @yogeshwaran10 in
  https://github.com/BerriAI/litellm/pull/50268
- fix(anthropic): reasoning_effort "none" disables thinking on Claude models that think by default by @ryan-crabbe-berri
  in https://github.com/BerriAI/litellm/pull/50541
- test(e2e): add a Codex row where a sub-agent must read the task its parent hands it by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50494
- feat(ui): set deployment weights in key and team router settings by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50552
- fix(mcp): derive MCP bridge and session keys with the FIPS provider's KBKDF by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50032
- fix(responses): surface mid-stream upstream errors that arrive without an event type by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/50466
- test(integration): give each kill-burst its own prompts so cached control replies cannot stand in for late traffic by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/50569
- test(integration): budget proxy restart tests from calibrated boot time by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/49761
- fix(otel): name the routed model on auto-router LLM spans by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/50498
- fix(proxy): hold DB_RECONCILE_LOCK around credential create, update and delete by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50551
- fix(anthropic): refresh the WIF bearer token on the connection error retry by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50570
- test(translation): expect redacted thinking blocks on Azure and Bedrock Mantle messages after #49076 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50576
- refactor(ui): clear hardcoded English from dashboard JSX by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50575
- fix(anthropic): exchange Google identity tokens again on refresh and read oidc/ references out of
  ANTHROPIC_IDENTITY_TOKEN by @kerry-berri in https://github.com/BerriAI/litellm/pull/50583
- test(proxy): delete 28 dead skipped tests in test_key_generate_prisma.py by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50550
- fix(router): a cancelled or retried attempt releases its io-token reservation and least-busy count by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50486
- feat(proxy): per-request header opts a stream into usage.cost without the global include_cost_in_streaming_usage flag
  by @kerry-berri in https://github.com/BerriAI/litellm/pull/50574
- fix(completion): accept a tool_choice that forces an OpenAI hosted tool by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50578
- fix(accounting): stop delivery metrics from scanning retained receipts on every flush by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50565
- fix(key/info): return 400 instead of 500 when no key is provided by @apex-mochen in
  https://github.com/BerriAI/litellm/pull/43577
- fix(gemini): add the Flex above-200k cache read price to gemini-3.1-pro-preview rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/50607
- test(observability): match the full card number instead of a 4111 substring that timestamps can contain by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50612
- fix(proxy): align ownership and scope handling by @mateo-berri in https://github.com/BerriAI/litellm/pull/50600
- feat(proxy): total_timeout bounds a whole non-streaming request by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/50496
- fix(cli): end the local login when lite logout cannot check the OS keychain by @zoveki in
  https://github.com/BerriAI/litellm/pull/50098
- fix(ui): label every budget reset time in the Admin UI with UTC by @zoveki in
  https://github.com/BerriAI/litellm/pull/50591
- fix(proxy)!: price expanded wildcard /model/info rows as the model their calls route to by @paveln83 in
  https://github.com/BerriAI/litellm/pull/49128
- fix(bedrock): derive the web identity session policy per AWS caller by @tavren27 in
  https://github.com/BerriAI/litellm/pull/50592
- perf(router): skip unused deployment reads in the callback filter step and cache anthropic capability probes by
  @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50641
- test: update stale integration expectations and backport the Together e2e repin (#50601) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50756
- test(integration): drop the empty-string n case from the Gemini long decode test by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50794
- test: update the spend tests that still expected the pre-ledger accounting queues by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50805
- fix(router): backport the mid-stream request fallback fix (#50260) to rc/1.110.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50798
- test: repair four integration tests on rc/1.110.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50855
- fix(redis): backport the per-request Redis batch scope leak fix (#50751) to rc/1.110.0 by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/50949
- fix(router): backport the registry lock fix (#50933) to rc/1.110.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50993
- security(proxy): backport #51254 to rc/1.110.0 by @shrey-berri in https://github.com/BerriAI/litellm/pull/51263
- fix(router): backport request field validation to rc/1.110.0 by @narmstrong-berri in
  https://github.com/BerriAI/litellm/pull/51514
- fix: backport #51334, #51380 and main's dependency bumps to rc/1.110.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51854
- fix: backport #51451, #51449 and #51715 to rc/1.110.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/51858
- fix(spend): backport PostgreSQL 12 delivery migration compatibility by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/51894
- fix: backport #52005 to rc/1.110.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/52114
- fix: backport #50845, #51110, #51057 and #52102 to rc/1.110.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52149
- fix: backport 22 merged fixes to rc/1.110.0 by @kerry-berri in https://github.com/BerriAI/litellm/pull/52244
- fix(auth): apply current team limits in the pre-body rate limit check (rc/1.110.0) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/52369

## New Contributors

- @kaust1495 made their first contribution in https://github.com/BerriAI/litellm/pull/44944
- @PrabalParihar made their first contribution in https://github.com/BerriAI/litellm/pull/48393
- @davanstrien made their first contribution in https://github.com/BerriAI/litellm/pull/49056
- @devin-gupta made their first contribution in https://github.com/BerriAI/litellm/pull/49188
- @adityabatra072 made their first contribution in https://github.com/BerriAI/litellm/pull/45662
- @alchemicjon made their first contribution in https://github.com/BerriAI/litellm/pull/47398
- @meryemsakin made their first contribution in https://github.com/BerriAI/litellm/pull/41011
- @tc3oliver made their first contribution in https://github.com/BerriAI/litellm/pull/47484
- @qibinjin made their first contribution in https://github.com/BerriAI/litellm/pull/50046
- @pasqualtroncone made their first contribution in https://github.com/BerriAI/litellm/pull/39737
- @qtim0 made their first contribution in https://github.com/BerriAI/litellm/pull/50137
- @julienparenti made their first contribution in https://github.com/BerriAI/litellm/pull/50255
- @sidsri14 made their first contribution in https://github.com/BerriAI/litellm/pull/50073
- @JeongCheolLee made their first contribution in https://github.com/BerriAI/litellm/pull/48385
- @alekc made their first contribution in https://github.com/BerriAI/litellm/pull/38086
- @chuckiihub made their first contribution in https://github.com/BerriAI/litellm/pull/49851
- @HootRock made their first contribution in https://github.com/BerriAI/litellm/pull/47980
- @MukeshK17 made their first contribution in https://github.com/BerriAI/litellm/pull/50244
- @thinhnx128 made their first contribution in https://github.com/BerriAI/litellm/pull/50538
- @Hugo-DDT made their first contribution in https://github.com/BerriAI/litellm/pull/49076
- @apex-mochen made their first contribution in https://github.com/BerriAI/litellm/pull/43577

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.109.1...v1.110.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). This release is signed
with the key introduced in
[commit `e82a3c6`](https://github.com/BerriAI/litellm/commit/e82a3c646908ba0a6ee0beddc4310d7a6cac4065).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the published signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.109.1
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.109.1/cosign.pub \
  ghcr.io/berriai/litellm:v1.109.1
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- security(proxy): backport #51254 to stable/1.109.x by @shrey-berri in https://github.com/BerriAI/litellm/pull/51264
- chore: bump litellm 1.109.0 -> 1.109.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/51298

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.109.0...v1.109.1

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.109.0
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.109.0

982 PRs. 144 added, 424 fixed, 60 changed, 17 improved, 9 removed. 5 need action

### Action required

- **Routing and fallbacks:** Change string fallback targets to lists of model names (#48943)
- **Caching:** Switch `cache_params.type` from `disk` to `local` or `redis`, since the `disk` cache backend (diskcache)
  has been removed (#48114)
- **Routing and fallbacks:** Add `optional_pre_call_checks: ["enforce_model_rate_limits"]` to keep a hard `rpm` cap on
  deployments (#48873)
- **Vertex AI and Gemini:** Set `drop_params: true` or stop sending `temperature`, `top_p` and `top_k` to Gemini 3.6
  Flash, 3.5 Flash-Lite and newer (#47645)
- **Deployment:** Deploy Lens from its own chart and set `lens.*` in your values (#49169)

### Highlights

- **Admin UI:** Added a Chat UI with a model hub, image generation and usage metrics (#48108)
- **Routing and fallbacks:** Added mid-stream fallback continuation so a streaming chat cut off mid-answer continues on
  the configured fallback (#41127)
- **Deployment:** Added `LITELLM_OFFLINE_MODE` to turn off every fetch LiteLLM makes on its own with one switch (#48096)
- **Cost tracking and pricing:** Added `model_info.pricing_provider` to price a deployment from another provider's
  catalog rates instead of $0 (#47620)
- **Vertex AI and Gemini:** Added Gemini 3.1 Flash TTS support, including multi-speaker voices and `mp3`, `opus`, `alaw`
  and `mulaw` output (#31915)
- **SDK:** Fixed tool calls on `completion()` and `responses()` failing with `No module named 'mcp'` on base SDK
  installs (#45961) <sup>Also in [1.108.4](https://github.com/BerriAI/litellm/releases/tag/v1.108.4)</sup>

### All changes

<details><summary><b>OpenAI</b> (19)</summary>

- Added per-deployment workload identity on non-chat routes, realtime and the moderation guardrail (#39966)
- Added the 12-hour cache write rate for `gpt-5.6-cyber` (#48246)
- Added OpenAI `gpt-6.1-terra` with pricing (#48429)
- Added Batch and Ultrafast 12-hour cache write rates for OpenAI models (#48433)
- Added `gpt-6-rosalind` to the model cost map with its published prices (#49268)
- Added `gpt-6-astra-law` with pricing from the OpenAI pricing page (#49444)
- Fixed 400 errors and $0 spend logs on `gpt-transcribe` calls without `response_format` (#44021)
- Fixed nonstreaming `aiohttp_openai` responses dropping `service_tier` (#47263)
- Fixed `prompt_cache_retention` such as `24h` being silently dropped instead of sent upstream (#47480)
- Fixed `/health` marking OpenAI and Azure audio chat models unhealthy (#47730)
- Fixed OpenAI `context_length_exceeded` errors raising `BadRequestError` instead of `ContextWindowExceededError`
  (#47954)
- Fixed 12-hour prompt cache writes on `openai/gpt-5.6` and newer billing at the 30-minute rate (#48088)
- Fixed uncatalogued ChatGPT models hitting an unsupported Chat Completions endpoint (#48244)
- Fixed the whole `reasoning_effort` dict not being sent when chat is bridged to Responses (#48807)
- Fixed 400 `invalid_beta` on Agents API calls through the OpenAI passthrough (#49009)
- Fixed empty `e.response.text` on OpenAI and Azure errors so the upstream error body is readable (#49079)
- Changed OpenAI 401 and 404 `invalid_request_error` to raise matching exceptions, not `BadRequestError` (#32537)
- Changed the ChatGPT session id to derive from `prompt_cache_key` for stable cache affinity (#42014)
- Changed `gpt-6-luna` Decisions cache rates to the standard cached and write rates (#48066)

</details>

<details><summary><b>Azure</b> (18)</summary>

- Added Entra ID auth, including keyless auth, for Azure Decisions on `/v1/decisions` and `/v1/systemone` (#46539,
  #48529)
- Added access to Foundry agents through the project Responses API for `azure_ai/agents/<name>` (#47717)
- Added `azure_ai/MAI-Code-1.1-Flash` (#47779)
- Added `max_input_tokens` of 32768 for `azure_ai/Microsoft-Decision-1` (#48434)
- Added `outputContentFormat=markdown` support on `/ocr` for Azure Document Intelligence (#48926)
- Fixed Foundry chat requests losing OpenAI prompt cache breakpoints (#45299)
- Fixed `/v1/responses` 404 on dated `api_version` deployments and `azure_ai` Grok reasoning token billing (#46377)
- Fixed under-billed Grok reasoning tokens on `azure_ai` when the deployment name lacks "grok" (#46969)
- Fixed Azure realtime over WebRTC failing with a 404 on `client_secrets` and an invalid token on the SDP exchange
  (#47316)
- Fixed 400 from Foundry when tool results contain `tool_reference` parts on chat (#48032)
- Fixed 400 on `azure_ai/claude-*` when using `thinking.block_binding` (#48033)
- Fixed Responses API calls that use an explicit v1 Azure base URL (#48118)
- Fixed 404 on Azure vector store retrieve, update and delete (#48224)
- Fixed null audio capability metadata on two Azure audio snapshot models (#48475)
- Fixed Azure `context_length_exceeded` raising `BadRequestError` so `context_window_fallbacks` never ran (#48616)
- Fixed batch calls on unversioned `azure/` o3, o4-mini, o3-mini, gpt-4o and gpt-4o-mini billing at the standard rate
  (#49182)
- Changed `max_input_tokens` to 128000 for `gpt-chat-latest` on Azure (#48252)
- Improved Entra auth by reusing credentials and tokens across requests and refreshing them off the event loop (#46421,
  #47348, #48769)

</details>

<details><summary><b>Anthropic</b> (16)</summary>

- Fixed a fake `[System: ...]` message being added to tool-call-only assistant turns sent to Anthropic (#34822)
- Fixed PDFs sent as chat `image_url` being rejected with 400 by sending them as document blocks (#46984)
- Fixed Claude `json_schema` answers losing keys listed only in `required` and escaping non-ASCII characters (#47478)
- Fixed replayed `redacted_thinking` blocks being dropped, and Bedrock Converse 400s when sent twice (#47489)
- Fixed `clear_tool_uses` `input_tokens` trigger ignoring the system prompt, which delayed clearing (#47857)
- Fixed native Anthropic responses omitting a null `stop_sequence` (#47987)
- Fixed streamed responses leaving native web search fees out of the reconstructed usage cost (#48528)
- Fixed `drop_params` not dropping `speed` on `claude-opus-4-7`, which Anthropic rejects with 400 (#48764)
- Fixed 400 from beta-gated body fields when `drop_params: true`, including Claude Code and Codex traffic (#48793)
- Fixed `model_context_window_exceeded` being reported as `stop` instead of `length` (#48874)
- Fixed 400 on `/v1/messages` with many strict tools under `drop_params` by retrying without `strict` (#49102)
- Fixed Claude `pause_turn` reported as finished and refusal explanations dropped on chat and Responses (#49192)
- Fixed 500 on a non-string role or tool call id, now a 400 that names the field (#49237)
- Fixed `metadata.user_id` being dropped on Anthropic `/v1/messages` pass-through routes (#49333)
- Changed the default `max_tokens` for unmapped Anthropic models from 4096 to 128000 (#48502)
- Changed the opening prompt usage estimate in the Chat Completions adapter to be off by default (#48633)

</details>

<details><summary><b>AWS Bedrock</b> (28)</summary>

- Added context and output token limits for the Nova Sonic models (#48247)
- Added pricing for native `guardrailConfig` trace usage to spend and `x-litellm-response-cost` (#48278)
- Added `global.openai.gpt-6.1-terra` and `us.openai.gpt-6.1-terra` Bedrock models with pricing (#48441)
- Added token counting for three Mantle-native Bedrock Claude models (#48682)
- Added published Priority, Batch and Flex prices to 46 Bedrock regional rows (#49113)
- Fixed Bedrock Voxtral transcription returning 400, logging $0 spend and ignoring `language` (#41565)
- Fixed `Unknown provider=None` 404 for Bedrock models missing from the cost map (#43290)
- Fixed 400 errors on Bedrock Kimi K3 Converse calls with `max_tokens` below 16 (#43875)
- Fixed 400 `invalid beta flag` on Claude Code auto mode requests that carry no `safeguards` (#44471)
- Fixed a malformed Bedrock batch JSONL line failing the upload with a 500 instead of a 400 (#45992)
- Fixed `post_call` guardrails not scanning Claude output on `invoke-with-response-stream` passthrough (#46524)
- Fixed Claude `json_schema` streams dropping reasoning and thinking blocks and ending on `tool_calls` with no tool
  calls (#46863)
- Fixed JSON schema requests failing on Fable 5 and Sonnet 4.6 and losing adaptive thinking on Haiku 5.5 (#46870)
- Fixed `bedrock_request_metadata_fields` being ignored on the `/bedrock` pass-through routes (#47040)
- Fixed Bedrock Opus 4.8 and Sonnet 5 dropping reasoning on `json_schema` requests by trying native output first
  (#47100)
- Fixed Bedrock batch jobs ignoring a configured control-plane endpoint (#47260)
- Fixed AWS region lookups through Vault blocking the event loop and stalling other requests on the worker (#47331)
- Fixed $0 spend and `ModelNotMappedError` for `bedrock/claude_platform/<id>` calls (#48150)
- Fixed `max_input_tokens` to 922000 on Bedrock GPT models and added Mantle token counting for `claude-opus-5-5`
  (#48479)
- Fixed Bedrock rejecting `strict` tool schemas by retrying without `strict` under `drop_params` (#48733)
- Fixed 400 on Bedrock when Codex repeats its tool list across turns (#49006)
- Fixed region-prefixed Bedrock embedding models not routing to their region or billing its price (#49072)
- Fixed `bedrock_mantle/openai.gpt-5.6-cyber` token limits and endpoints to match its model card (#49350)
- Fixed `max_output_tokens` for Bedrock GovCloud West Llama 3 models, now 8192 (#49543)
- Changed `converse-stream` pass-through to stream frames through post_call guardrails instead of buffering the reply
  (#46307)
- Changed `/bedrock` pass-through routes to apply a model's `guardrailConfig`, returning 400 if Bedrock cannot use it
  (#47429)
- Changed Bedrock pass-through to use request metadata as the session id, fixing 400s with `missing_session_id: reject`
  (#49193)
- Changed Bedrock Invoke and Mantle Claude to use the model's own default `max_tokens` (#49724)

</details>

<details><summary><b>Vertex AI and Gemini</b> (34)</summary>

- Added Gemini 3.1 Flash TTS support, including multi-speaker voices and `mp3`, `opus`, `alaw` and `mulaw` output
  (#31915)
- Added a setting to drop chosen `anthropic-beta` values on the Vertex AI pass-through routes (#47185)
- Added `LITELLM_GEMINI_DEFAULT_MAX_OUTPUT_TOKENS` to set the output limit for requests that set none (#47542)
- Added `thought_signature_in_tool_call_id` to keep Gemini tool call ids short for clients that cap them (#47692)
- Added a 2026-06-30 deprecation date to `vertex_ai/veo-2.0-generate-001` (#47847)
- Added Batch rates for two Llama 4 MaaS models so Vertex batch jobs no longer bill at on-demand rates (#48085)
- Added Vertex batch prices above 200k tokens and image output prices for Gemini models (#48945)
- Fixed the Gemini 3 sampling deprecation warning logging on every request, now once per model per worker (#40868)
- Fixed `vertex_ai/*` keys not listing partner, Veo and embedding models and dropping publisher prefixes (#41959)
- Fixed Gemini TTS `/v1/audio/speech` calling Google twice and logging 0 tokens in spend (#44551)
- Fixed 400 from compaction, thinking display and tool change betas on Claude via Vertex AI and Azure AI (#44747)
- Fixed context caching on Vertex AI failing when a custom `api_base` is set (#44783)
- Fixed streamed Vertex AI pass-through calls missing the regional 10% uplift and custom deployment prices (#44795)
- Fixed Gemini not receiving integer enum values in tool parameters (#44908)
- Fixed Vertex Claude batches returning 404 at create (#45715)
- Fixed cache-marked requests listing all `cachedContents` on every call and creating duplicate caches (#46857)
- Fixed Vertex AI rate limit errors returned as 403 when the error text contains 403 (#47134)
- Fixed Gemini audio input and cached audio billed at the Standard rate on flex, priority and batch tiers (#48086)
- Fixed `gemini-2.5-flash-native-audio` video input billed at the text rate instead of the audio/video rate (#48248)
- Fixed Gemini 2.5 rejecting tool results with images and the history replay that follows (#48428)
- Fixed Vertex AI shared credential cache growing without bound across credential and project pairs (#48442)
- Fixed Vertex AI image sizes outside the old lookup table silently producing square output (#48463)
- Fixed slow Google credential requests blocking the proxy worker on Claude `/v1/messages` (#48523)
- Fixed explicit Gemini and Vertex embedding timeouts silently becoming 300 seconds (#48690)
- Fixed Gemini grounding keeping only the first web source for a passage (#48745)
- Fixed `labels` on `vertex_ai/claude-*` returning 400 by sending them as `X-Vertex-AI-Labels` (#48753)
- Fixed 400 on `countTokens` and `generateContent` when repeated fields are a single object or null (#48771)
- Fixed Vertex Claude `/v1/messages` returning 400 when the SDK sends `anthropic-version` as a header (#48814)
- Fixed Claude web search billing per request on Vertex AI deployments priced in `model_info` (#49160)
- Fixed batch image output billed at the Standard rate on `gemini-nano-banana-2.1` and `gemini-3.1-flash-lite-image`
  (#49317, #49358)
- Changed Gemini 3.6 Flash, 3.5 Flash-Lite and newer to refuse `temperature`, `top_p` and `top_k` without `drop_params`
  (#47645)
- Improved rerank latency by reusing cached Google credentials on every request (#48430)
- Improved failure logs for Gemini and Vertex pass-through calls by adding the URL model and declared provider (#49075)
- Removed the floor `deprecation_date` from `gemini-3.1-flash-lite-image` (#48587)

</details>

<details><summary><b>Other providers</b> (3)</summary>

- Added 11 new providers: ai&, BigModel, CLF AI Gateway, Hostinger Router, Kyma API, Nace, OpenCode Go, OpenInfer,
  Refuseless, StreamLake and ZeroGPU (#38958, #39324, #41006, #41034, #43874, #44863, #46523, #48140, #48497, #48563,
  #48756)
- Added models, endpoints and options for smaller providers (31 PRs) (#41021, #41522, #46156, #46875, #47401, #47473,
  #47610, #47690, #47785, #47812, #48158, #48251, #48335, #48448, #48450, #48453, #48498, #48621, #48651, #48676,
  #48677, #48735, #48871, #48998, #49252, #49280, #49281, #49282, #49287, #49297, #49542)
- Fixed issues and updated behavior on smaller providers (41 PRs) (#38736, #40152, #43390, #44723, #45092, #45567,
  #46091, #46861, #46945, #46959, #47091, #47423, #47424, #47432, #47495, #47784, #47794, #48121, #48254, #48265,
  #48268, #48270, #48455, #48522, #48527, #48668, #48684, #48706, #48707, #48778, #48820, #48837, #49068, #49158,
  #49278, #49344, #49458, #49462, #49498, #49502, #49616)

</details>

<details><summary><b>Chat completions</b> (17)</summary>

- Fixed streams with `logprobs` ending in a 500 error frame before the finish chunk (#33549)
- Fixed 500 errors when a prompt template omits `initial_prompt_value` or `final_prompt_value` (#39762)
- Fixed rebuilt streamed text completions returning null `finish_reason` and zero `prompt_tokens` (#44349)
- Fixed Foundry deployments and Claude fallbacks getting the wrong cache options, which caused 400s (#45295)
- Fixed non-streaming chat dropping upstream response headers on `bedrock_mantle/` and other OpenAI-like providers
  (#46928)
- Fixed chat streams failing with a proxy error when progress chunks have no choice index (#46947)
- Fixed the overhead header under-reporting on chat requests when guardrails add `litellm_metadata` (#47790)
- Fixed streamed chunks containing `[DONE]` being read as end of stream and dropped (#47832)
- Fixed completions streams including `usage` when it was not requested (#48052)
- Fixed an upstream `abort` on streamed chat completions returning a clean HTTP 200 instead of a server error (#48328)
- Fixed unbalanced think tags in merged streams and SSE lines splitting on characters other than CR/LF (#48755)
- Fixed 400 on system-first models like Qwen3.5 when a later `developer` message appears (#48897)
- Fixed streamed chat completions with `n>1` rebuilding each choice (#49002)
- Fixed streaming clients missing tool execution when OpenAI-compatible providers end tool calls with `stop` (#49388)
- Changed the `include_usage` stream chunk to send an empty `choices` array like OpenAI (#47109)
- Changed stalled stream reads to raise a 408 `litellm.Timeout` on chat, messages and responses (#47198)
- Changed streams that end without a finish reason to fail as errors instead of reporting a normal completion (#47665)

</details>

<details><summary><b>Responses API</b> (34)</summary>

- Added `max_agentic_loops` support to raise the streamed MCP auto-execute round cap above 5 (#47688)
- Added resuming background response streams with `stream` and `starting_after` on retrieve (#48819)
- Added Codex client `tool_search` support on Anthropic and other bridged providers, cutting input tokens (#48972)
- Fixed Responses API logging tasks being dropped by garbage collection and cut off at shutdown (#31074)
- Fixed non-stream MCP auto-execute on `/v1/responses` logging and billing only one of its two model calls (#43667)
- Fixed 400 from malformed `prompt_cache_breakpoint` on `/v1/responses` with `drop_params: true` (#45330)
- Fixed later turns on an open Responses WebSocket skipping deployment checks and not counting toward budgets (#45727)
- Fixed streamed `/v1/responses` events showing the backend deployment name in nested `response.model` (#46662)
- Fixed `/v1/responses` on Claude dropping returned and replayed `compaction` items (#46754)
- Fixed Responses WebSocket running `pre_call` guardrails on turn one only and rebilling that cost every turn (#47013)
- Fixed OpenAI pass-through `GET /responses/{id}` being billed again on every call (#47171)
- Fixed background spend not counting toward the key's project or per-model budgets (#47504)
- Fixed the billed cost of background responses not reaching key and team loggers (#47506)
- Fixed failed Responses streams billing 0 tokens and bridged `/v1/messages` stream failures not being reported (#47537)
- Fixed `clear_tool_uses_20250919` being silently dropped for `openai/` models on the Responses API (#47861)
- Fixed per-call `input_cost_per_token` and `output_cost_per_token` being ignored by `responses()` (#48119)
- Fixed 500 when replaying `web_search_call` input items that have no `action` (#48417)
- Fixed audio, PDF and image tool results and history media being dropped in Responses and Gemini conversions (#48484)
- Fixed retries from `previous_response_id` returning 400 on Bedrock after a failed turn (#48647)
- Fixed Responses params the chat bridge cannot translate causing 400s like `max_tool_calls` on Bedrock Claude (#48655)
- Fixed typed streaming text access breaking on `/v1/responses` when `logprobs` is omitted (#48686)
- Fixed `moderation` on `/v1/responses` being dropped before the OpenAI call (#48708)
- Fixed later citation batches and pending citations being dropped when streaming Responses (#48747)
- Fixed replayed Responses output items being rejected by OpenAI because of a null `created_by` (#48783)
- Fixed an empty `function_call_output` reaching models as serialized JSON instead of an empty tool result (#48845)
- Fixed Responses compaction by dropping params it rejects and sending Azure compaction to the v1 route (#48876)
- Fixed Responses item order, phase and boundaries not being replayed on the next chat turn (#48912)
- Fixed bridged Responses requests losing the requested text verbosity when sent to chat completions (#49049)
- Fixed deployment `itpm` and `otpm` limits not being checked or counted on later Responses WebSocket turns (#49069)
- Fixed `litellm.responses()` through `litellm_proxy/` leaving `e.body`, `e.code` and `e.type` empty on errors (#49073)
- Fixed dict `reasoning_effort` losing `mode` and `context` on Azure, ChatGPT, Perplexity, xAI, Fireworks and Copilot
  (#49082)
- Fixed repeated Codex tools being merged for all callers, now only merged when `drop_params` is on (#49112)
- Fixed native `/v1/responses` WebSocket turns not counting toward key and tag `tpm_limit` (#49257)
- Changed a lone Responses built-in tool on Claude to return 400 before token counting (#48798)

</details>

<details><summary><b>Messages API</b> (14)</summary>

- Fixed web-search-only requests coming back without native search blocks on streamed replies (#40967)
- Fixed retried `/v1/messages` attempts mixing up usage and spend logs, and exhausted retries billing only the last
  (#45194)
- Fixed `safeguard_results` and `stop_details` missing from streamed `/v1/messages` `message_delta` events (#46096)
- Fixed the `clear_tool_uses` polyfill ignoring `clear_at_least`, `exclude_tools` and `clear_tool_inputs` (#47123)
- Fixed `/v1/messages` PDF documents being sent to Azure OpenAI models as images instead of file parts (#47166)
- Fixed 500 on `/v1/messages` and count_tokens for null or numeric `tool_result` text, now a 400 (#47347)
- Fixed 400 `Tool reference not found` for tool names over 64 chars when a guardrail rewrites `/v1/messages` (#47434)
- Fixed canceled `/v1/messages` streams not closing the upstream request (#48220)
- Fixed `stop_sequences` being ignored for OpenAI models on `/v1/messages` (#48534)
- Fixed the client's `anthropic-beta` replacing the deployment's on `/v1/messages` (#48594)
- Fixed `/v1/messages` streams reporting zero `input_tokens` in `message_start` when bridged to Chat Completions
  (#48618)
- Fixed Anthropic-format `tool_choice` crashing input token counting and causing false budget refusals (#48624)
- Fixed 400 on `/v1/messages` caused by a non-spec `custom` object in tool definitions (#48893)
- Fixed Mistral thinking text being lost on streaming `/v1/messages` (#49059)

</details>

<details><summary><b>Realtime</b> (4)</summary>

- Added Soniox realtime speech-to-text on `/v1/realtime` with `stt-rt-v5` (#44822)
- Fixed Gemini Live ignoring `session.update` instructions and tools, and answering text clients with audio (#39864)
- Fixed `/health` reporting OpenAI realtime deployments with a missing or invalid key as healthy (#41233)
- Fixed sessions going silent when a transcript guardrail sent `turn_detection` with no `type` to OpenAI (#44939)

</details>

<details><summary><b>Embeddings, images and audio</b> (8)</summary>

- Added a per-request input batch limit on `/v1/embeddings` to cap how many inputs one call can send (#44574)
- Fixed video status and content polling failing with per-model keys by keeping `model_id` in video ids (#44614)
- Fixed `aws_polly/standard`, `long-form` and `generative` being sent with the `neural` engine (#47963)
- Fixed image generation ignoring `max_retries` and Router retries multiplying upstream attempts (#48705)
- Fixed async image edits with no image returning HTTP 500 instead of 400 (#48872)
- Fixed key and team `router_settings` being ignored on `/v1/images/generations` (#49286)
- Changed unsupported transcription providers to return 400 naming the provider and model instead of 500 (#47971)
- Removed `dall-e-2` and `dall-e-3` support, and image generation without a model now returns 400 (#48703)

</details>

<details><summary><b>Batches and files</b> (8)</summary>

- Added routing of `POST /v1/batches` to batch deployments and `supported_endpoints` on `/model_group/info` (#47376)
- Fixed 400 on `GET /files/{id}/content` with raw `gs://` file ids from the unmanaged Vertex batch flow (#40621)
- Fixed fine-tuning jobs failing with 400 for files uploaded with `target_model_names` (#46552)
- Fixed completed batches skipping success callbacks and losing usage under redaction (#47192)
- Fixed file lists showing every file on the shared key and ignoring `limit` and `after` with `require_managed_files`
  (#47682)
- Fixed batch retrieve showing zero prompt and completion tokens (#47740)
- Fixed unbillable batches blocking file deletes and new-batch polling (#48752)
- Fixed unmanaged `gs://` Vertex batches being costed through the wrong deployment and reading zero spend (#49301)

</details>

<details><summary><b>Vector stores</b> (5)</summary>

- Added OpenSearch k-NN search as a vector store provider (#47759)
- Fixed `/rag/ingest` and `/rag/query` ignoring team provider credentials and denying viewers and team JWTs (#45497)
- Fixed team key vector store search failing when the team's first model is from a different provider (#46894)
- Fixed team and key Allowed Vector Stores being ignored on `/v1/responses` `file_search` without a registry (#48915)
- Improved Vertex AI Search vector store searches by reusing HTTP/2 connections and OAuth tokens (#40631)

</details>

<details><summary><b>Token counting</b> (10)</summary>

- Added one log line per token count call with its id, model and count (#47657)
- Fixed `/v1/messages/count_tokens` and `/utils/token_counter` failing on histories with a compaction block (#44784)
- Fixed DeepSeek V4 token counts missing Azure's billed tokens by using DeepSeek's own tokenizer (#47173, #47353)
- Fixed `count_tokens` overcounting PDFs about 12x for OpenAI and Azure models (#47554)
- Fixed token counts retrying a failed HuggingFace tokenizer download and adding about 23s per request (#47586)
- Fixed HTTP 500 when counting tokens for Anthropic search results and unsupported blocks (#48699)
- Fixed token counts for OpenAI models newer than the tiktoken table by using `o200k_base` (#48728)
- Fixed a loaded Hugging Face tokenizer being hidden when a later download fails (#48916)
- Changed Responses input token counts to match inference, fixing Claude counts with tools and `text.format` (#47363)
- Improved `token_counter` for inline `auto` images, including images under 768 pixels, with no HTTP requests (#48526)

</details>

<details><summary><b>MCP</b> (27)</summary>

- Added upstream status and response body to the log when an MCP health check fails (#44125)
- Added support for redeeming an ID-JAG as an RFC 7523 `jwt-bearer` grant on the gateway token endpoint (#46748)
- Added Authorization URL, Token URL and Scopes fields to OAuth Delegate and True Passthrough server forms (#46941)
- Added tool search and multi-select to the MCP toolset editor in the Admin UI (#48601)
- Added failure logging for MCP SDK request rejections, shown as `MCP: request_rejected` (#49184)
- Fixed `LITELLM_MCP_TOOL_LISTING_TIMEOUT` not applying to paginated `tools/list` on `/mcp` (#46513)
- Fixed `tools/list` returning an empty list when servers answer 429, now retried with an error if all fail (#46649)
- Fixed 412 on MCP calls with `id_jag_subject_source: refresh_token` after an Okta OIDC login (#46745, #46747, #47004)
- Fixed the caller's LiteLLM key being forwarded to upstream MCP servers when `Authorization` is in `extra_headers`
  (#46932)
- Fixed VS Code sign-in to DCR bridge MCP servers when the upstream rejects loopback redirect URIs (#46940)
- Fixed 403 when `proxy_admin_viewer` stores its own MCP credentials (#46994)
- Fixed large MCP SSE tool results failing, and invalid size limits breaking MCP discovery and tool calls (#47034)
- Fixed streamed MCP auto-execute billing only the first of its two model calls (#47422, #47445, #48899)
- Fixed an upstream MCP 429 on session handshake being reported as an internal error (#47569)
- Fixed MCP OAuth sign-in callback returning 403 behind AWS WAF by sealing the `litellm_cp_return_to` cookie (#47595)
- Fixed per-user auth MCP servers missing from `/mcp-rest/tools/list` and `/mcp` `tools/list` (#47677)
- Fixed streaming MCP follow-ups on `/v1/responses` dropping all but the latest tool round (#47698)
- Fixed slow MCP tool calls delaying response headers until the SSE ping (#47897)
- Fixed MCP management routes to follow the gateway's existing access rules (#48080)
- Fixed a readonly MCP toolset URL returning every tool instead of only the toolset's tools (#48095)
- Fixed oversized SSE tool catalogs returning a generic 500, now 502 with the size limit and pagination advice (#48424)
- Fixed MCP toolset OAuth login advertising a resource URL that clients reject (#48474)
- Fixed revoked or expired browser sessions still being accepted during gateway authorization (#48494)
- Fixed MCP OpenAPI loading to accept valid YAML specs (#48622)
- Fixed MCP tools in both `allowed_tools` and `disallowed_tools` still being callable (#48625)
- Fixed MCP tools hidden by discovery guardrails still being callable by name (#48669)
- Changed admin-owned team keys to reach only their team's MCP servers and toolsets (#49161)

</details>

<details><summary><b>Agents</b> (10)</summary>

- Added the pi harness to `litellm.agent()` and fixed harness turn `cost` ignoring prompt cache prices (#45467)
- Added request log entries for rejected A2A calls to forbidden or unknown agents (#49492)
- Fixed OpenCode via `litellm.agent()` using the script's folder instead of the sandbox, and hanging on resume (#47530)
- Fixed Gemini Managed Agents create returning 400 for `name` and interactions dropping inline `agent_config` (#48750)
- Fixed `/a2a` calls to completion-bridge agents logging $0 on send and no spend row on stream (#49150)
- Fixed 404 on `/a2a/{agent_id}/message/stream` and `/v1/a2a/{agent_id}/message/stream` (#49471)
- Fixed agent `litellm_params.api_key` not being sent as bearer auth on A2A calls (#49474)
- Fixed agent list and detail responses showing non-admins the backend URL instead of the proxy URL (#49483)
- Fixed a blank search embedding model returning 503 instead of the `*_not_configured` 400 on agent and skill search
  (#49485)
- Changed proxy refusals on `/a2a` POST routes to return JSON-RPC errors (#49476)

</details>

<details><summary><b>Guardrails</b> (21)</summary>

- Added opt-in `response_masked_data` on PANW Prisma AIRS `post_call` blocks (#46219)
- Added `num_retries` to `generic_guardrail_api` for checks lost after connecting (#46965)
- Added a native Reco guardrail that blocks requests on Reco errors unless `fail_on_error: false` (#48243)
- Added Ovalix guardrail scanning of files, tool calls and tool results (#49309)
- Added `litellm.guardrails.apply` SDK helper to invoke configured guardrails and get native findings (#49460, #49469,
  #49470)
- Fixed guardrail masks on messages and tools not reaching Bedrock Converse requests (#45874)
- Fixed `generic_guardrail_api` rejecting Gemini native tools that have no `type` key (#46338)
- Fixed corrupted numbered PII tokens in Presidio when one value matches several entities with `output_parse_pii`
  (#47024)
- Fixed `hide-secrets` missing secrets in tool results, tool inputs, `tool_calls` arguments, and system prompts (#47122)
- Fixed generic guardrails with `mode: pre_mcp_call` being rejected at startup so MCP calls went unchecked (#48060)
- Fixed pass-through guardrails scanning `litellm_metadata` fields added by LiteLLM, which caused false matches (#48276)
- Fixed `hide-secrets` ignoring `skip_tool_message_in_guardrail` (#48689)
- Fixed guardrails chosen in a Responses WebSocket frame not running, and a 500 with other guardrail settings (#48725)
- Fixed Responses tool results not reaching `texts` guardrails (#48827)
- Fixed `google_text_moderation` scanning embeddings input (#48934)
- Fixed guardrail blocks on streamed `/v1/messages` not returning Anthropic events (#49010)
- Fixed streamed `/v1/completions` skipping `post_call` guardrails for masking and blocking (#49035)
- Fixed mid-stream upstream errors on `/v1/messages` being turned into a guardrail 400 (#49088)
- Changed guardrail blocks mid-stream to end chat completions streams with an error event, not a cut connection (#46953)
- Changed `lakera_v2` `on_flagged: block` to reject PII-only detections and added `on_flagged: mask` (#48944)
- Improved streaming by running sampled guardrail scans in the background so chunks no longer pause (#48952)

</details>

<details><summary><b>Caching</b> (4)</summary>

- Fixed streamed cache hits dropping reasoning, citations and audio and reordering tool calls (#32096)
- Fixed `cache_control` being stripped from caller messages and tools, which broke caching on Claude fallbacks (#35602)
- Fixed the cache key's model group being read from caller metadata instead of the router's metadata (#48917)
- Removed the disk cache backend, so `cache_params.type: disk` now stops proxy startup (#48114)

</details>

<details><summary><b>Routing and fallbacks</b> (44)</summary>

- Added mid-stream fallback continuation so a streaming chat cut off mid-answer continues on the configured fallback
  (#41127)
- Added Kubernetes pod discovery to spread load across pods behind a headless service `api_base` (#44342, #44393,
  #44666)
- Added opt-in filtering that keeps chat requests off deployments flagged as non-chat (#46257)
- Added the `x-litellm-priority` header to set request priority (#47618)
- Added opt-in session repinning to the replacement deployment after a successful failover (#48206)
- Added a `clamp` mode for complexity routing that keeps the caller's smaller output token limit (#48632)
- Added deployment `rpd` and `tpd` daily limits to `enforce_model_rate_limits` (#48875, #48957)
- Added inferring custom classifier tiers from model mappings, and fixed a crash on plan-mode requests (#48987)
- Fixed weighted failover skipping healthy same-group deployments under affinity (#32309)
- Fixed `content_policy_fallbacks` not applying after `POST /fallback` or `/config/update` changes (#45428)
- Fixed an explicit `allowed_fails: 3` not counting failures and fallbacks cooling down healthy deployments (#46183)
- Fixed a `bedrock_mantle` deployment's `mode` switching sibling deployments between Chat Completions and Responses
  (#46263)
- Fixed prompt caching affinity ignoring tools and the `/v1/messages` system prompt when choosing a deployment (#46411)
- Fixed all-cooled router 429 rows in SpendLogs not recording which deployments were cooling (#47120)
- Fixed `stream_timeout` cutting off slow answers when Bedrock serves a `stream=True` call without streaming (#47162)
- Fixed key and team `router_settings` reaching the provider and dropping retries, fallbacks and timeout (#47257)
- Fixed 500s from `router_settings.default_priority` or an integer `priority`, and now reject a malformed `priority`
  (#47498)
- Fixed fallback retries logging a negative completion time and dropping latency-routed groups (#47541)
- Fixed prompt caching affinity raising on non-dict `tools` entries instead of returning the provider's 400 (#47565)
- Fixed cut Responses streams returning `server_error` instead of continuing on a fallback without prefill (#47672)
- Fixed `IndexError` and wrong deployment lookups when deployments are deleted or added concurrently (#47680)
- Fixed native Responses latency using different units than bridged responses in latency-based routing (#47727)
- Fixed the router sending image requests to `supports_vision: false` deployments in mixed model groups (#48149, #48152,
  #48241)
- Fixed Decisions calls routing to deployments whose provider does not support them (#48175)
- Fixed 500s on every request to a model group after one negative or NaN latency sample under latency routing (#48216)
- Fixed tag fail-open groups rejecting unmatched tags after affinity or cooldown filtering (#48470)
- Fixed one caller's exhausted forwarded Claude subscription putting the shared model into cooldown for others (#48485)
- Fixed proxy-wide wildcard deployments shadowing a team's own wildcard deployment for that team's keys (#48490)
- Fixed complexity router replacing the held `user_turn` route on Codex compaction requests (#48627)
- Fixed session tier pins diverging between proxy workers when using Redis (#48645)
- Fixed nested environment references in router classifier connections being sent literally (#48717)
- Fixed lifecycle events not passing through on background OpenAI Responses streams that cannot fall back (#48817)
- Fixed new fallback rules erasing older ones when Redis refuses `DEL` (#48999)
- Fixed a deployment's own `model_id` being overridden by the request body's (#49045)
- Fixed 429s on requests without `max_tokens` and token counters not dropping to real usage after calls (#49054)
- Fixed streamed context window errors skipping fallbacks when they occur before any output (#49293)
- Fixed large requests silently falling back to heuristic routing when they exceed the classifier's input limit (#49306)
- Fixed queued requests waiting until a 408 when a dead replica left expired scheduler queue entries (#49387)
- Changed per-deployment `reasoning_effort_levels` to apply on every provider and route, including `azure_ai` (#46601)
- Changed tag routing to use only prefixed caller tags once `tag_routing_prefix` is set (#47428)
- Changed router `allowed_fails` to keep a lone deployment with no fallback in rotation instead of returning 429
  (#48644)
- Changed `user_turn` routing so child agent requests keep their own tier pin (#48701)
- Changed Router init to reject string fallback targets that never routed (#48943)
- Removed the deployment `rpm` filter from `enable_pre_call_checks` (#48873)

</details>

<details><summary><b>Cost tracking and pricing</b> (36)</summary>

- Added `s3://` URI support for `LITELLM_MODEL_COST_MAP_URL` (#46972)
- Added `model_info.pricing_provider` to price a deployment from another provider's catalog rates instead of $0 (#47620)
- Added `x-litellm-upstream-model` header so pass-through upstreams can report the model name for spend (#48275)
- Added a per-guardrail spend breakdown to user, team and organization daily activity (#48702)
- Fixed Responses-style bodies sent to `/cursor/chat/completions` not being logged or billed (#30277)
- Fixed cached and reasoning token counts dropped from streamed usage, pricing streams at the full input rate (#36678)
- Fixed per-second deployment rates billing per token on native `/v1/messages` (#42417)
- Fixed streams with no backend usage being recorded at 0 tokens and $0 instead of the token estimate (#44230)
- Fixed background interactions going unbilled after a crash, a late restart or on models with their own `api_key`
  (#45743)
- Fixed daily tag spend being lost when the Redis tag buffer write failed (#47307)
- Fixed deployments with `model_info.base_model` such as `azure/eu/o3` billing $0 on every request (#47497)
- Fixed unpriced Decisions model versions billing $0 and malformed replies failing with an unclear error (#47508)
- Fixed non-streamed requests adding double their recorded cost to key spend (#47510)
- Fixed $0 billing for undated `azure/eu/*` and `azure/us/*` models and added Volcengine `doubao-seed-2-1` rows (#47561)
- Fixed live budget counters missing the partial cost of streams that fail mid-flight (#47741)
- Fixed key, team, user and daily spend rows being dropped when the proxy stops right after a request (#48131)
- Fixed Azure AI Sonnet 5.5 cache read pricing, Azure web search cost and retired model dates in the cost map (#48188)
- Fixed batch costs billing 12-hour cache writes at the plain batch write rate (#48259)
- Fixed Price Data Reload wiping custom pricing of DB models, which logged $0 spend on `/v1/messages` (#48486)
- Fixed `extra_spend_tag_headers` not matching mixed-case header names (#48620)
- Fixed `gpt-5-nano` priority pricing using an input price OpenAI does not sell (#48763)
- Fixed a NaN or infinite cost blocking daily spend writes and returning 500 on non-streaming calls (#48829)
- Fixed SDK calls sharing one `metadata` dict being billed for earlier calls' Bedrock guardrail traces (#48923)
- Fixed a gateway's `usage.cost` being billed as 0 on chat, Responses and streamed calls (#48953)
- Fixed streamed `usage.cost` disagreeing with the spend row the proxy writes (#48955)
- Fixed response cost differing between the header, spend log and budget counters (#48993)
- Fixed wrong rates for long-prompt Gemini Pro batch and long-context Azure GPT-6 Astra Flex requests (#49114)
- Fixed explicit zero prices being discarded in batch cache, speech and Perplexity search costs (#49294)
- Fixed rerank token usage missing from spend logs (#49308)
- Fixed provider-reported totals booking all spend on output, now split by the cost map rate ratio (#49357)
- Fixed streamed bridged `/v1/messages` spend booked as input 0 and discounts applied twice (#49365)
- Fixed `/openai` pass-through `/v1/decisions` calls logged at $0 with no tokens (#49392)
- Changed streamed `/v1/completions` without `stream_options` to bill from provider usage like chat (#45366)
- Changed daily activity reports and exports to show missing model and key values under fallback buckets (#48925)
- Removed the legacy `max_tokens` cost map field in favor of `max_input_tokens` and `max_output_tokens` (#48471)
- Updated cost map prices for models on smaller providers (17 PRs) (#47411, #47623, #48694, #48825, #48844, #48849,
  #48858, #48879, #48884, #48891, #48900, #48978, #49123, #49124, #49125, #49146, #49148)

</details>

<details><summary><b>Logging and observability</b> (39)</summary>

- Added key alias, user and end user to Langfuse generation metadata on OTEL v2 (#42697)
- Added `maximum_spend_logs_size` to delete the oldest spend logs first once they exceed a size limit (#47450, #47451,
  #47500)
- Added a warning log when `drop_params` drops a requested reasoning level (#47761, #48933)
- Added `disable_pre_routing_error_logs` to skip spend rows for pre-routing rejections (#48239)
- Added `is_silent_experiment` marker on mirrored `silent_model` calls in spend logs and callbacks (#48888)
- Added diagnostics that identify aiohttp connection pool saturation behind request timeouts (#49499)
- Fixed 404 when deleting callbacks configured under `callbacks` or `failure_callback` (#42740)
- Fixed Responses `instructions` still reaching request and response logs when message logging is turned off (#43315)
- Fixed OTel spans reporting full cost for cache hits and added a cache-hit flag (#43604)
- Fixed failed OTel spans showing an empty status message instead of the error message (#44185)
- Fixed spend logs ignoring the caller's `litellm_session_id` when `request_correlation_in_logs: true` (#44199)
- Fixed Langfuse showing no time to first token for `langfuse_otel` calls (#45597)
- Fixed provider-side 401s missing from `litellm_deployment_failure_responses` and `litellm_deployment_state` (#46668)
- Fixed Prometheus `/metrics` not reporting a value for the in-memory spend queue size (#46956)
- Fixed the proxy printing plaintext at startup with `json_logs` on, so the banner and model list are now JSON (#47035)
- Fixed mid-stream failure alerts reporting `https://api.openai.com` and dropping deployment, key and team (#47045)
- Fixed `CustomLogger` receiving both sync and async failure hooks on async call failures (#47124)
- Fixed a Prometheus-enabled backend returning 404 on `/metrics` during startup (#47129)
- Fixed legacy `s3` success callback writing no object for streamed `/v1/messages` calls (#47156)
- Fixed root logger INFO lines being dropped when `json_logs` is on and `LITELLM_LOG` is set (#47175)
- Fixed Prometheus deployment failure metrics exporting `api_provider="None"` on many failure paths (#47384)
- Fixed spend log size-based cleanup over-deleting rows after a Postgres statistics reset (#47449, #47501)
- Fixed per-team Arize sampling to decide by trace id so every pod keeps or drops the same traces (#47468)
- Fixed dropped streams being logged with 0 prompt and completion tokens instead of the usage already sent (#47838)
- Fixed `spend_logs_metadata` being `null` on `/v1beta/interactions` spend log rows (#47848)
- Fixed key and team Langfuse destinations losing user, tags and session on OTel v2 without global Langfuse keys
  (#48718)
- Fixed excluded requests like `/model/info` still exporting auth and database spans on OTEL v2 (#48720)
- Fixed proxy logs staying red after a failed request under `--detailed_debug` (#48966)
- Fixed `/v1/models` requests missing from the caller's OTEL trace (#49141)
- Fixed `llm_exceptions` alerts firing on every `BudgetExceededError` rejection (#49290)
- Fixed image generation requests refused by the router missing from failure logging (#49349)
- Fixed failure metrics losing deployment ids for blocked requests and Ollama metadata lookups calling the wrong server
  (#49727)
- Changed `langfuse_otel` to set trace-level name, input, output and tags on traces LiteLLM starts (#42705)
- Changed OTel spans to omit cost when the price lookup failed instead of reporting 0 (#44187)
- Changed Prometheus to count successful fallbacks under the originally requested model (#45555)
- Changed proxy 401 auth rejections to log one WARNING line without a traceback (#48613)
- Changed pass-through routes to trace as `litellm.passthrough` instead of `chat` with OTel v2 or GenAI semconv (#48675)
- Changed OTel v2 to stop printing span JSON to stdout unless the operator asks (#48723)
- Improved `--detailed_debug` logs by printing the request body only where it enters and leaves the proxy (#48973)

</details>

<details><summary><b>Keys, teams and auth</b> (33)</summary>

- Added assigning a project to a key that has none through `/key/update`, without regenerating the key (#41700)
- Added an opt-in setting for key owners to edit `max_budget` and `budget_limits` on `/key/update` (#44763)
- Added mapping of propagated `baggage` values to budget tags (#47358)
- Added per-provider and per-model rpm/tpm requirements for `enforce_project_model_quota` (#47693)
- Added per-request resolution of `oidc/google/<audience>` `api_key` references (#47703)
- Added `general_settings.claude_code_marketplace_auth_required` to put the Claude Code marketplace behind a key
  (#48980)
- Added choosing the session team for Claude Code gateway users (#49001)
- Fixed `/team/block` and `/team/unblock` not applying to cached teams until the cache expired (#35643)
- Fixed `default_key_generate_params.allowed_routes` being ignored on key generation (#41236)
- Fixed SCIM PATCH dropping enterprise extension attributes, now stored in `metadata.scim_enterprise` (#46738)
- Fixed 401 when an admin-configured `api_key` is an `oidc/file/` or `oidc/env/` reference (#47341)
- Fixed SCIM group delete leaving memberships and members' team keys active, and removing members one at a time (#47544)
- Fixed deleted keys staying usable on other workers until the auth cache TTL expired (#47609)
- Fixed 403 on `/typesafe` Jev calls with `typesafe/*` allowlists and added Jev to Admin UI model pickers (#47697)
- Fixed model family and access group entries in `model_max_budget` never being enforced (#47722)
- Fixed team member `total_spend` showing lower than current cycle spend (#48260)
- Fixed negative RPM and TPM limits being stored, they now return 422 (#48444)
- Fixed concurrency slots staying occupied after finished streams, so keys got rejected with SSE keepalive on (#48452)
- Fixed team members' spend never resetting after a temporary budget increase on a member using the team default
  (#48495)
- Fixed 500 on `/key/generate` and `/user/new` with `get_spend_routes` and no license, now 403 (#48623)
- Fixed key edit and regenerate sending `duration: ""` when the expiry field is blank (#48634)
- Fixed `max_end_user_budget_id` not applying to new end users on cached keys (#48704)
- Fixed per-model end user budgets not being enforced for master-key calls that send `user` (#48815)
- Fixed TPM reservations ignoring chat media and overcounting Responses tool images as base64 text (#48865)
- Fixed credential `PATCH` overwriting the stored secret with its masked read-back value (#48950)
- Fixed CLI SSO and Claude Code gateway team lists changing order after team writes (#49033)
- Fixed `/health` probing models a key or team is not allowed to use, including wildcard key models (#49155)
- Fixed `team_id_upsert` not creating the `team_id_jwt_field` team on UI SSO login (#49256)
- Fixed exhausted key or member budgets blocking model discovery and key and user info calls (#49463)
- Changed `/key/info` to return a generic 500 for unexpected database errors (#46190)
- Changed personal keys to inherit MCP and agent access from owner teams under `personal_key_model_access_from_teams`
  (#46293)
- Changed key `budget_duration` and `budget_id` updates to need admin rights, like `max_budget` (#47681)
- Changed free installs to refuse new SSO accounts past five users without locking out existing SSO users (#48097)

</details>

<details><summary><b>Admin UI</b> (57)</summary>

- Added shareable URL state for Usage views and links from Internal Users to Usage (#43425)
- Added a general settings option to enable wildcard model listings from the dashboard (#43624, #47979)
- Added separate display of subscription-covered providers and account fees on the Usage page (#44772)
- Added your own member spend and budget per team to the Your Teams page (#45674)
- Added Delete to the guardrail detail page with a typed-name confirmation shared with the table row (#45893)
- Added admin-defined custom tags and metadata from `model_info` on the Model Hub (#46064)
- Added a 1 hour cache write cost field to the add model and model edit forms (#46830)
- Added `LITELLM_UI_USE_SI_TERMINOLOGY` to show SI instead of AI in the Admin UI (#47440)
- Added a failed state with Retry on the Logs table, Usage totals and Caching chart when fetches fail (#47671)
- Added client usage inspection for users and team members (#47974)
- Added sorting of virtual keys by expiry, activity, spend and limits (#48074, #48105, #48106, #48107, #48109)
- Added usage charts and PDF export to Aria answers (#48094)
- Added a Chat UI with a model hub, image generation and usage metrics (#48108)
- Added PDF, text, `.docx` and `.xlsx` document uploads to Chat (#48137)
- Added an admin setting for the default Usage time range (#48207)
- Added budget period tooltips to key, team, user and organization spend tiles (#48487, #48488)
- Added sorting and persistent display ordering to the Model Group Alias table (#48500)
- Added the `authorization` MCP auth type to the create and edit server forms (#48629)
- Added Chat replies that keep running after the browser closes, with Stop to cancel (#49461)
- Added an optional deep research mode in Chat with persistent source citations (#49508, #49531)
- Fixed the key edit form not prefilling Organization from the key's `org_id` (#39535)
- Fixed UI request logs not showing the internal user's email (#41150)
- Fixed the upgrade notice undercounting new features and fixes for patch releases (#46942)
- Fixed negative prices being saved on the model edit form (#46978)
- Fixed Model Hub showing stale Unhealthy status instead of the newest health check (#47552)
- Fixed Admin UI snippets still showing the retired example master key (#47612)
- Fixed team per-model rate limit and budget pickers missing access-group models (#47630)
- Fixed Tool Policies page and `/v1/tool/list` staying empty with `use_redis_transaction_buffer` enabled (#47653)
- Fixed empty headers blocking pass-through endpoint creation and authentication showing off for free users (#48081)
- Fixed MCP results being dropped on Chat follow-up messages (#48124)
- Fixed the Download CSV Template button in bulk invite doing nothing (#48199)
- Fixed copy icons in key and log details silently failing over HTTP (#48425)
- Fixed empty value cells for String settings in general settings (#48431)
- Fixed the Aria button blocking Logs pagination by moving it into the dashboard header (#48454)
- Fixed deleted model parameters returning after saving and refreshing (#48456)
- Fixed denied or failed search tool calls showing `No results found` instead of the error (#48464, #48478)
- Fixed Decisions Playground hiding chat models that also declare decision endpoints (#48504, #48505)
- Fixed Connect showing the light logo in dark mode and Chat omitting configured branding (#48532)
- Fixed the spend log detail drawer breaking for request IDs containing `#`, `?` or `%` (#48630)
- Fixed guardrail wizard navigation buttons being hidden when topics are selected (#48688)
- Fixed the Playground not showing reasoning for `/v1/responses` (#48850)
- Fixed Simple auto router setup hiding Responses models that Advanced setup offers (#48851)
- Fixed the Aria Agent avatar showing as a broken image (#48890)
- Fixed budget-only team saves silently revoking an unrestricted team's direct model access (#49258)
- Fixed Z.AI credential fields missing from the Add Model provider form (#49314, #49325)
- Fixed auto router templates not resolving when a `*` catch-all lists models over a partial wildcard (#49331)
- Changed the Chat page to be on by default, and `enable_chat_ui: false` still hides it (#46918)
- Changed the Playground chat to a single composer with a Settings popover and a reply inspector panel (#46934)
- Changed the unset Budget Reset Period label from `n/a` to `Never resets` (#47065)
- Changed budget dialogs to show spend limit and rate limits without a collapsed Optional Settings section (#47662)
- Changed the upgrade notice to follow the changelog instead of the latest GitHub release (#47998)
- Changed gateway and usage assistance into a single Aria Agent (#48082)
- Changed the Aria empty model state to show in the model picker instead of a banner (#48223)
- Changed auto router setup to start with two models and move classifier options under Advanced (#48451)
- Changed keyboard hint chips across the Admin UI to one shared style (#48885)
- Removed the separate hosted telemetry request sent on Chat submissions (#48225)
- Removed the deprecated Old Usage page at `/ui/old-usage`, as `/ui/usage` shows everything it did (#49284)

</details>

<details><summary><b>Deployment</b> (18)</summary>

- Added a boot warning when config `environment_variables` replaces a key already set in the process environment
  (#47165)
- Added `suppress_startup_output` to turn off startup prints and stop repeated Search Tools lists on reload (#47708)
- Added a `litellm-setup` agent skill for self-hosting setup (#47731)
- Added `LITELLM_DISABLE_LATEST_RELEASE_CHECK` to turn off the outbound latest release check (#48065)
- Added `LITELLM_OFFLINE_MODE` to turn off every fetch LiteLLM makes on its own with one switch (#48096)
- Added a pre-upgrade check for old spend-log rows that would fail the `(api_key, startTime)` index build (#48493)
- Added `serviceName` and `servicePort` to Helm `ingress.extraPaths` to route paths to custom Services (#48674)
- Fixed workers staying stale on configuration changes after a Redis reconnect (#43313)
- Fixed `litellm --num_workers 2` crash-looping on slow hosts (#45039)
- Fixed `--reload` ignoring `--num_workers`, now honored on uvicorn 0.50.0 or newer (#45909)
- Fixed environment variables removed from the database staying active on running workers until restart (#46709)
- Fixed rare lock hangs by requiring `anyio>=4.14.0` (#47378)
- Fixed proxy startup being blocked by compressible `api_key` values that fit in the Postgres index (#48911)
- Fixed tag spend and queued success callbacks being lost on proxy shutdown (#48988)
- Changed the Terraform module to default its component images to the module release tag (#46960)
- Changed `litellm-helm` to stop installing placeholder models into every install (#47056)
- Changed the pre-migration check to a rolled-back dry run of pending migrations (#48961)
- Removed the bundled Lens subchart from both Helm charts, which now connect to a separately deployed Lens (#49169)

</details>

<details><summary><b>SDK</b> (8)</summary>

- Added support for Python 3.15 (#48359)
- Fixed tool calls on `completion()` and `responses()` failing with `No module named 'mcp'` on base SDK installs
  (#45961) <sup>Also in [1.108.4](https://github.com/BerriAI/litellm/releases/tag/v1.108.4)</sup>
- Fixed `mock_response=""` sending a real provider request instead of returning an empty mock (#48266)
- Fixed deprecated MCP helper imports requiring optional MCP dependencies (#48615)
- Fixed `Unclosed client session` warnings from evicted aiohttp SDK clients (#48650)
- Fixed `httpx.ReadError: Connection closed` on streams using the aiohttp transport's own session (#48920)
- Changed `import litellm` to raise `ImportError` when the `_native` extension is missing (#48852)
- Improved provider timeout errors to name the expired phase and limit instead of `after None seconds` (#48250)

</details>

<details><summary><b>Performance</b> (12)</summary>

- Fixed memory growth on proxies without Redis, which queued a budget spend increment per request (#46831)
- Fixed the first `/openapi.json` request blocking a worker for about 6 seconds (#47352)
- Fixed `LiteLLM_ToolTable` writes scaling with workers, and `call_count` now counts real tool calls (#48089)
- Improved `lite` command startup time by no longer importing the full SDK (#46803)
- Improved streaming so long buffered streams no longer stall other requests on the same worker (#46925)
- Improved proxy responsiveness on very large OpenAI chat completions requests (#46967)
- Improved streaming speed on OpenAI-compatible providers by cutting per-chunk overhead (#47030)
- Improved proxy latency by freezing the startup heap so gen-2 GC passes no longer pause requests for 0.6 to 0.8 s
  (#47137)
- Improved routing by resolving deployment usage limits once instead of on every request (#47393)
- Improved savings rollup speed by reading deployment pricing from the router's cached model info (#47400)
- Improved proxy CPU use on streamed OpenAI and Azure responses by removing caught exceptions on every chunk (#49166)
- Improved request logging speed by skipping the base64 image scan on plain text (#49228)

</details>

<details><summary><b>Other</b> (33)</summary>

- Added `lite claude --subscription` to keep the claude.ai login while routing through the proxy (#47385)
- Added `lite codex --subscription` to keep the ChatGPT login (#48741)
- Added each model group's reasoning efforts to pi, OpenCode and Codex when launched through `lite` (#48949)
- Fixed agentic web search follow-ups losing the provider prefix for Bedrock Mantle, OpenRouter and Bedrock models
  (#38885)
- Fixed proxy errors returning the string `"None"` for `type` and `param` instead of `null` (#39540)
- Fixed Claude Code web searches sending the instructional prefix to the search provider (#43458)
- Fixed partial wildcards like `cloudflare/@cf/*` listing no models on `/v1/models` and `/model/info` (#46390)
- Fixed `POST /model/update` dropping the `model_info` fields sent in the request (#46902)
- Fixed 400 `Invalid JSON` on request bodies sent with `Content-Encoding: zstd` or `gzip` (#47418)
- Fixed an `api_base` ending in `/` adding `//` to the provider path and causing 404 errors (#47535)
- Fixed `lite pi` sending no session id, so sessions now group and `session_affinity` can pin them (#47700)
- Fixed `lite login` tokens being treated as expired after a day when the proxy still accepts them (#47712)
- Fixed WebSocket connections ignoring SSL verification, custom CA bundles, client certificates and proxies (#47968)
- Fixed 404 on model discovery when `/claude_code_gateway` is the client base URL (#48221)
- Fixed missing usage on native decisions calls being reported as zero tokens and $0 cost (#48261)
- Fixed non-object JSON request bodies crashing parsing and auth errors, they now return 400 (#48438)
- Fixed Decisions responses to keep missing probabilities absent while preserving explicit `0.0` (#48524)
- Fixed `/config/field/update` storing boolean settings as text instead of JSON booleans (#48595)
- Fixed concurrency slots not being released when synthetic streams complete (#48628)
- Fixed client disconnects during body upload returning misleading errors, they now abort with 499 (#48640)
- Fixed Decisions providers returning empty or non-JSON 200 bodies raising an unhandled validation error (#48662)
- Fixed `lite codex` aliases of Codex-known models missing that model's catalog entry (#48894)
- Fixed new model rows not applying on every worker as soon as they are written (#49034)
- Fixed partial wildcard health checks probing models outside the wildcard (#49060)
- Fixed model listing for wildcard aliases over a provider org showing models that cannot be routed (#49152)
- Fixed Headroom compression and retrieval reaching different pods by forwarding tenant-scoped session affinity (#49255)
- Fixed HTTP 500 on unrelated model edits when a model has saved access windows (#49316)
- Changed shared-handler errors to report the right `type` instead of always `internal_server_error` (#39555)
- Changed customer list routes to paginate, defaulting to 50 customers with page sizes from 1 to 100 (#48700)
- Changed management and health route errors to stop reporting `type: auth_error` and to use fitting status codes
  (#48739)
- Changed `litellm_settings.drop_params` to apply to Claude Code and Codex requests (#49058)
- Changed `/v1/decisions` to honor a deployment's own `supports_audio_input` and `supports_video_input` flags (#49207)
- Removed the System One question count cap in Decisions (#47985)

</details>

---

[Full changelog](https://github.com/BerriAI/litellm/compare/v1.108.0...v1.109.0)

> [!TIP] The `lts` image tag always points to the latest LTS release. Pull `ghcr.io/berriai/litellm:lts` to stay on the
> newest LTS patch

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.4
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.108.4 (LTS)

10 PRs. 7 fixed, 1 changed. No action needed to upgrade

### Changes

- **AWS Bedrock:** Fixed 400s from GLM, GPT-6 Luna and Nova 2 on Bedrock when the conversation carries Claude's signed
  thinking (#50399)
- **AWS Bedrock:** Changed `/bedrock` pass-through routes to enforce the model's `guardrailConfig` over any guardrail
  the caller sends (#47429)
- **Vertex AI and Gemini:** Fixed Vertex AI Claude batches failing with 404 at create (#50365)
- **Messages API:** Fixed `chatgpt/` models on `/v1/messages` dropping encrypted reasoning between turns (#50456)
- **Messages API:** Fixed `/v1/messages` to OpenAI sending `background: true` upstream, which billed full runs that came
  back empty (#50462)
- **Embeddings, images and audio:** Fixed `/v1/videos` polls failing with per-model keys or hitting the wrong provider
  account with a 404 (#44614)
- **Routing and fallbacks:** Fixed team keys being served by a proxy-wide wildcard instead of the team's own BYOK
  wildcard deployment (#48490)
- **SDK:** Fixed `completion()`, `responses()` and `messages` with tools failing with `No module named 'mcp'` on a base
  install, broken since v1.106.0 (#45961)

---

Backport #50568 · Backport #50605 · Backport #50693 ·
[Full changelog](https://github.com/BerriAI/litellm/compare/v1.108.3...v1.108.4)

> [!TIP] The `lts` image tag always points to the latest LTS release. Pull `ghcr.io/berriai/litellm:lts` to stay on the
> newest LTS patch

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.3
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.108.3 (LTS)

11 PRs. 3 fixed. No action needed to upgrade

### Changes

- **AWS Bedrock:** Fixed every request failing on a Bedrock deployment with `api_base: ""`, which answered 500 or 400
  (#50449)
- **MCP:** Fixed tool results over 1 MiB failing with `SSE stream ended without a response`, broken since v1.103.0
  (#47034)
- **Guardrails:** Fixed model-level `post_call` guardrails checking each response twice and calling the moderation
  provider twice (#50463)

---

Backport #50484 · Backport #50487 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.108.2...v1.108.3)

> [!TIP] The `lts` image tag always points to the latest LTS release. Pull `ghcr.io/berriai/litellm:lts` to stay on the
> newest LTS patch

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.2
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.108.2 (LTS)

12 PRs. 11 fixed, 1 changed. No action needed to upgrade

### Changes

- **OpenAI:** Fixed `openai/` deployments with an empty `api_key` sending `OPENAI_ADMIN_KEY` as the bearer token
  (#50218)
- **AWS Bedrock:** Fixed Converse `service_tier` so unsupported tiers answer 400 and `reserved`, `auto` and
  `standard_only` are honored (#50360)
- **AWS Bedrock:** Fixed Invoke dropping the `per-turn-control-2026-07-01` beta on Claude 4.5 and newer (#50362)
- **Vertex AI and Gemini:** Fixed chirp text-to-speech ignoring `vertex_location`, so US and EU deployments call their
  multi-region host (#50392)
- **Chat completions:** Fixed `response_format: json_object` on `openai/responses/*` and `azure/responses/*` answering
  400 about the word json (#50267)
- **Chat completions:** Fixed base64 PDFs sent to Claude as `image_url` answering 400, and Bedrock JSON schema calls
  dropping thinking (#50280)
- **Responses API:** Fixed `/v1/responses/compact` returning 500 when a `during_call` guardrail is on by default
  (#50274)
- **Embeddings, images and audio:** Fixed audio transcription errors echoing the full provider reply, transcript
  included, to clients and logs (#50325)
- **MCP:** Changed hosted MCP tools that a translated route cannot run to return a clear 400, or be dropped with
  `drop_params` (#50348)
- **Routing and fallbacks:** Fixed groups that accept unmatched tags rejecting requests after affinity or cooldown
  filtering (#48470)
- **Routing and fallbacks:** Fixed prompt caching routing not pinning follow-ups to one deployment when
  `turn_off_message_logging` is on (#50276)
- **Cost tracking and pricing:** Fixed spend rows being dropped and valid keys getting 401 while Postgres restarts or
  shuts down (#50132)

---

Backport #50297 · Backport #50326 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.108.1...v1.108.2)

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). This release is signed
with the key introduced in
[commit `e82a3c6`](https://github.com/BerriAI/litellm/commit/e82a3c646908ba0a6ee0beddc4310d7a6cac4065).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the published signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.1
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.108.1/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.1
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- ci: run the OSV scan and unit tests on stable, rc and lts branches (#50086) [backport lts/1.108.x] by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/50088
- test: fix stale unit tests on 1.108 LTS by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50091
- fix(backport): backport 21 main fixes plus 2 prerequisites to lts/1.108.x for v1.108.1 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/50136
- fix(passthrough): skip team deployments when picking proxy-wide pass-through credentials on lts/1.108.x by
  @kerry-berri in https://github.com/BerriAI/litellm/pull/50217

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.108.0...v1.108.1

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). This release is signed
with the key introduced in
[commit `e82a3c6`](https://github.com/BerriAI/litellm/commit/e82a3c646908ba0a6ee0beddc4310d7a6cac4065).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the published signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.108.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.108.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(a2a): normalize agent card protocolBinding casing before transport match by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37917
- fix(interactions): track cost and spend for Google Interactions API requests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/33310
- fix(bedrock): stop emitting an empty assistant delta after the finish_reason chunk by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36806
- fix(anthropic): reconcile enum with declared type in output_format schema by @dkindlund in
  https://github.com/BerriAI/litellm/pull/37882
- feat(azure_ai): support entra id / oauth auth on every azure ai foundry route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35415
- fix(ui): boot the UI image as an arbitrary uid by anchoring nginx writes under /tmp by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37982
- fix(proxy): parse form-encoded video edit/extension bodies after auth by @Souravrajvi0 in
  https://github.com/BerriAI/litellm/pull/36513
- fix(anthropic): keep legacy thinking budget_tokens on Claude 4.6 models on /v1/messages by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38108
- fix(utils): make prompt_token_calculator count claude models again by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38130
- fix(proxy): keep every value of a repeated form key, and gate the tests that hid it by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/37908
- fix(health): apply model_info.health_check_params to health check probes by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38101
- fix(runwayml): route every generation endpoint and fix video cost tracking by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38115
- fix(passthrough): attribute spend and release budget reservation on router-model /vllm and /azure routes by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38111
- fix: match OpenAI SDK wire format on image/video routes by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38104
- fix(ci): give three unit shards a job deadline that outlasts their pytest budget by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38139
- feat(ui): add Gemini Family auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/38138
- fix(logging_worker): carry queued tasks across event-loop change instead of dropping them by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38144
- feat(proxy): enforce vector-store upload security controls on /v1/rag/ingest by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38135
- test(e2e): pin require_managed_files enforcement behind a marker-gated stack phase by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38117
- refactor(ui): move the dashboard onto class-variance-authority by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38125
- refactor(utils)!: delete prompt_token_calculator by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38132
- fix(auto-router): list configured auto-routers in the usage picker before they have traffic by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38129
- refactor(ui): install the shadcn field primitive by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38126
- fix(complexity_router): keep both ends of a clipped classifier context turn by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38141
- fix(ci): ignore-list recursive form-field flatteners in recursive_detector by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38149
- fix(passthrough): stop leaking the caller's virtual key on credential-less Vertex passthrough by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38114
- fix(router): stop copying forwarded credentials into retry breadcrumbs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38133
- feat(e2e): record and replay streamed provider responses chunk-for-chunk by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38136
- fix: tolerate stream chunks without a choices key in stream_chunk_builder by @AkshaySasi in
  https://github.com/BerriAI/litellm/pull/34382
- fix(files): decode x-litellm-model encoded file_id in chat + responses by @hclsys in
  https://github.com/BerriAI/litellm/pull/29832
- fix(videos): forward uploaded source file on /v1/videos/edits to the provider by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38155
- fix(s3_v2): percent-encode object keys once so signed and sent URLs match by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38005
- feat(ui): add error-code drilldown for failed requests on caching page by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38156
- feat(search): add Grounding with Bing Search (bing_grounding) as a search provider by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38119
- ci: ban row-rewriting DML from prisma migrations by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37899
- fix(langsmith): keep root-run ids self-consistent so batch ingest stops rejecting header-tagged requests by
  @yucheng-berri in https://github.com/BerriAI/litellm/pull/38116
- ci(e2e): record the e2e suite weekly and replay it on weekdays with zero egress by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38163
- chore(codeowners): unown ui container plumbing and generated files by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38124
- fix(logging): skip parsing redacted tool call arguments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38169
- feat(complexity_router): bound the classifier context block, not each turn in it by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38145
- fix(http_handler): dispose aiohttp session when AsyncHTTPHandler is finalized without a running loop by @anmolg1997 in
  https://github.com/BerriAI/litellm/pull/36670
- fix(proxy): reset a stuck team member's budget by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37971
- fix(anthropic/bedrock): request summarized adaptive thinking for reasoning_effort and use provider thinking token
  counts by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37979
- fix(completion_extras): forward reasoning_effort=max through the Responses API bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38222
- feat(vertex_ai): add native Vertex AI Interactions API support by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38229
- test(mcp): drain the logging worker after each test so queued callbacks cannot leak into the next test by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38228
- fix(ui): forward OAuth issuer/authorization/token/registration URLs from the MCP server edit form by @yassin-berriai
  in https://github.com/BerriAI/litellm/pull/38154
- fix(together_ai): default endpoints to api.together.ai instead of api.together.xyz by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38233
- fix(bedrock_mantle): register a Bedrock runtime passthrough config so /bedrock/model/<deployment>/invoke works by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38231
- fix(router): resolve provider from api_base in deployment validation and acompletion by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38235
- fix(model_prices): raise bedrock_mantle gpt-5.6 max_input_tokens to Mantle's enforced 1050000 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38225
- fix(bedrock_mantle): normalize Codex input item types Mantle rejects by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38227
- fix(proxy): store the actual selected model in spend logs for Azure Model Router by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37770
- feat(router): per-group supported reasoning efforts with the max level by @tin-berri in
  https://github.com/BerriAI/litellm/pull/37897
- fix(proxy): stop expected 4xx responses from saturating worker CPU on failure logging by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38102
- fix(caching): use upstream RedisCluster on redis-py with per-connection recovery by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38171
- perf(auth): drop guaranteed-miss internal-cache Redis read from team object lookup by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38073
- fix(together_ai): route chat completions through a dedicated TogetherAIChatConfig by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38248
- fix(ui): read reasoning tokens from Responses API output_tokens_details by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/37952
- fix(dashboard): don't show a stale provider prompt-cache chip on a response-cache hit by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/37951
- fix(ui): render tag-based guardrail mode instead of crashing the guardrails page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37493
- fix(scim): return user_id as Group members[].value on transformed group responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38161
- fix(scim): preserve existing team memberships when POST /Users adoption carries no groups by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38166
- fix(router): support mid-stream fallback for anthropic_messages route type by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/38153
- fix(auth): support wildcard prefixes in jwt team_allowed_routes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37756
- feat(models): add missing Together AI serverless models to the cost map by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38230
- fix(cerebras)!: add max_retries and extra_headers to get_supported_openai_params by @deepanshululla in
  https://github.com/BerriAI/litellm/pull/36601
- fix(anthropic): translate tool_result document blocks in the /v1/messages bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38251
- fix(team): serialize member_add, member_delete, and delete under the team's advisory lock by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/37969
- docs(pr-template): split Caveats bullets into severity tiers and call for plain engineering language by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/38252
- fix(anthropic): carry tool_result document blocks through the /v1/messages responses bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38261
- fix(together_ai): pass tools through for models missing from the registry by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38265
- fix(anthropic): carry user-content document blocks through the /v1/messages responses bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38267
- fix(rerank): emit latency and cost headers on /rerank by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35419
- perf(streaming): add shared JSONFragmentAccumulator for Vertex and Anthropic by @deepanshululla in
  https://github.com/BerriAI/litellm/pull/36610
- fix(together_ai): strip internal thinking fields from outbound messages, keep reasoning_content by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38275
- fix(router): persist attempted_fallbacks and original_model_group into spend logs metadata by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38107
- fix(logging): redact tool call arguments to valid JSON and preserve null content by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38182
- fix(ui): stack policy flow builder below the popup layer so guardrail options render by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38273
- test: gate the test tree on B003 so a test cannot swap os.environ for a plain dict by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38274
- refactor(repositories): type prisma table access with one generic protocol by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38205
- fix(anthropic): buffer streamed responses carrying server-fulfilled tools so retrieval tool calls never reach the
  client by @mateo-berri in https://github.com/BerriAI/litellm/pull/36245
- test(together_ai): regression suite across chat, responses, and messages surfaces by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38283
- feat(logging): add async_post_call_failure_deployment_hook by @deepanshululla in
  https://github.com/BerriAI/litellm/pull/36657
- chore: bump litellm-enterprise 0.1.59 -> 0.1.60, litellm 1.99.0 -> 1.100.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38243
- test(e2e): cover Together AI reasoning, tool calls, template kwargs, and cost through a live proxy by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38286
- fix(logging): keep tracebacks for provider-originated 4xx errors by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38296
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38293
- refactor(ui): install the shadcn alert primitive by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38300
- refactor(ui): re-pull label, textarea, separator and skeleton from the registry by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38302
- feat(prometheus): configure deployment caller identity by @mphilippnv in https://github.com/BerriAI/litellm/pull/38221
- test(e2e): let the Together replayed-reasoning case survive a single provider miss by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38314
- fix(otel): map /v1/messages provider errors before failure logging by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38310
- fix(exceptions): map upstream status codes for providers with no exception_type branch by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38318
- fix(passthrough): record ownership of streamed responses under managed ids by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38320
- fix(proxy): encrypt streamed responses ids on /openai/v1/responses and /responses aliases by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38325
- test(cost-calc): pin the rate fallbacks inside a tiered-pricing tier by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38327
- test(e2e): cover the Bedrock provider-feature cells customers run by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38232
- fix(together_ai): fail open on response_format instead of dropping it for unregistered models by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38269
- fix(proxy): honor DATABASE_DISABLE_PREPARED_STATEMENTS in componentized entrypoints by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38363
- fix(anthropic-responses): preserve structured output strictness by @eugene-yao-zocdoc in
  https://github.com/BerriAI/litellm/pull/38211
- chore(typing): roll up the daily tech debt cleanups from Aug 20 to Aug 26 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37922
- fix(router): resolve hidden aliases for explicit lookup by @daniel-meismer-zocdoc in
  https://github.com/BerriAI/litellm/pull/38272
- fix(ui): keep focus in the add model public name input while typing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38366
- fix(model_prices): price 1-hour cache writes on claude-3-haiku and claude-3-opus at 2x input by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38371
- fix(proxy): keep the caller's Google token on credential-less Vertex passthrough under custom auth by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38299
- fix(mcp): preserve provider access token lifetime by @daniel-meismer-zocdoc in
  https://github.com/BerriAI/litellm/pull/38271
- chore(ui): remove stale "New" badges from the dashboard by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38374
- test(cost-estimate): pin the prices and period totals /cost/estimate returns by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38315
- fix(ci): let the mutation workflow find covered lines so it generates mutants by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38305
- fix(model_prices): raise bedrock_mantle gpt-5.5 and gpt-5.4 max_input_tokens to Mantle's enforced 1050000 by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38368
- fix(azure/realtime): authenticate realtime websocket with Azure AD token when no api-key by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/34658
- fix(bedrock): map reasoning_effort to reasoning.effort for OpenAI GPT-5.x on Converse by @6matt in
  https://github.com/BerriAI/litellm/pull/38279
- test(prometheus): cover caller-identity config failure cases by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38380
- fix(redis): support credential providers across clients by @eugene-yao-zocdoc in
  https://github.com/BerriAI/litellm/pull/38094
- fix(health): support `mode: image_edit` in health checks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38291
- fix(cost-map): add US data residency uplift to claude-sonnet-4-6 and mythos entries by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38369
- fix(anthropic): raise missing-credential error on /v1/messages passthrough by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38240
- fix(mcp): complete DCR bridge OAuth challenges by @daniel-meismer-zocdoc in
  https://github.com/BerriAI/litellm/pull/37384
- test(proxy): pin the request-validation contracts in proxy/_types.py by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38307
- docs(CLAUDE.md): add pull-before-work rule by @mateo-berri in https://github.com/BerriAI/litellm/pull/38386
- fix(anthropic): scale cache costs by fast mode and trust served speed by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38378
- fix(pricing): add azure gpt-5.6 cache write rates and correct data zone priority by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38370
- docs: tighten the pull-before-work rule in CLAUDE.md by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38389
- fix(health): strip credential fields from GET /health output by @Siraj637909 in
  https://github.com/BerriAI/litellm/pull/37090
- fix(minimax): attach MINIMAX_API_KEY on anthropic messages requests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38393
- refactor(ui): replace hand-picked z-index values with one named scale and lint it by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38282
- fix(health): probe Azure GA realtime path for transcription-only models by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38390
- fix(bedrock): parse cacheDetails for Converse 1h/5m cache write cost split by @danielva-monday in
  https://github.com/BerriAI/litellm/pull/36762
- fix(caching): flush async cache writes cancelled at event loop shutdown by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38385
- fix(router): resolve model_group_alias before pre-routing strategy dispatch by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38382
- feat(proxy): enforce rpm/tpm on model add + fix validation error title in UI by @kunal2002 in
  https://github.com/BerriAI/litellm/pull/36518
- refactor(ui): move every page header onto the shared PageHeader by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38306
- fix(proxy): stop cache eviction errors from failing /key/update by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38308
- fix(aiohttp): honor global ssl_verify on the aiohttp_openai handler path by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38400
- fix(logging_worker): rescue dequeued logging tasks lost at event loop close by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38394
- fix(caching): require the namespace delimiter when checking already-namespaced redis keys by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38403
- fix(prompts): reject keyed prompt_data with prompt_id and populate prompt version by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38404
- fix(cost_calculator): resolve real cost key when model_name alias contains '/' by @ksk2023 in
  https://github.com/BerriAI/litellm/pull/38344
- fix(cost-map): correct prompt_cache_min_tokens for Claude Fable 5 and backfill Anthropic re-export entries by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38405
- test(azure-ai): pin the 422 retry that drops the field the provider rejected by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38309
- refactor(ui): read the auto-router tier set through one row list by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38408
- fix(proxy): stop empty DB router_settings lists from clobbering yaml fallbacks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38406
- fix(team): allow no-reset default budgets for team members by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37708
- fix: forward image content lists to DeepSeek vision models by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38397
- fix(fireworks_ai): stop using the trace id as the session affinity key by @Hamjaster in
  https://github.com/BerriAI/litellm/pull/35754
- fix(gemini-realtime): keep the client's voice on Vertex AI native-audio Live by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38395
- fix(vertex_ai): bill Gemini grounding per unique web search query by @ousamabenyounes in
  https://github.com/BerriAI/litellm/pull/36397
- fix(health): make the image_edit health probe moderation-safe by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38417
- test: gate the test tree on fifteen assertion and handler rules it already satisfies by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38361
- fix(proxy): key lazy openapi stubs off registered features, not sys.modules by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38416
- fix(proxy): derive auto-router health from its underlying models by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38174
- fix(responses): let cache-control injection reach the system prompt from instructions by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38120
- fix(gemini): bill Google Maps grounding as its own SKU by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38418
- fix(speech): keep proxy metadata and completion cost through the TTS completion bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38414
- fix: map Gemini ON_DEMAND_FLEX traffic type to flex service tier by @bisma-nawaz in
  https://github.com/BerriAI/litellm/pull/37724
- feat(langfuse): support langfuse_environment as a per-key dynamic callback param by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38264
- feat(proxy): hide unhealthy models from model listings, opt-in by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38313
- fix(mcp): honor admin-entered OAuth URLs on authorize after issuer yield by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38379
- fix(model_prices): correct gemini-3.5-flash-lite flex cache-read pricing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38422
- fix(cost): price gemini-live-2.5-flash-native-audio realtime sessions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38419
- fix(cost-map): correct Gemini TTS and native-audio rates by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38412
- fix(prompts): propagate PATCHed prompt templates to every worker and pod by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38411
- fix(model_prices): bill gemini -latest/preview alias cache reads at 10% of input by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38423
- fix(proxy): sync search tools into the router on management writes by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38392
- feat(guardrails): track Azure Prompt Shield usage and cost with spend isolation by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38387
- fix(prompts): apply prompt templates before routing on /v1/responses and honor ignore_prompt_manager_model by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38407
- fix(cost): make cost-breakdown headers respect service tier by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38424
- fix(mcp): add litellm[mcp] extra and actionable error when streamable_http_client is missing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38399
- revert(proxy): remove router_model_name from auto-routed response bodies by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38429
- fix(google_genai): price streamed generateContent with the provider that served it by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36055
- fix(logging): stop billing and logging response reads as LLM calls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36890
- fix(budget): serialize model_max_budget before the /budget/update write by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38430
- fix(ui): block the auto-router submit on a missing classifier model and an orphaned keyword rule by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38427
- feat(complexity_router): heuristic-first classifier chaining by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38428
- test(e2e): un-skip the per-model budget update case by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38437
- fix(cost): stop double-billing cached tokens that overlap a modality by @Srivatsa03 in
  https://github.com/BerriAI/litellm/pull/37407
- feat(ui): add Teams list CSV export with budgets, model grants, and rate limits by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38436
- fix(mcp): accept raw x-litellm-api-key on streamable HTTP admission by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38364
- fix: bound row count on GET /spend/logs to stop unbounded LiteLLM_SpendLogs scans by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38420
- fix(scim): apply default_team_params (incl. models) to SCIM-created teams by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38433
- fix(prompts): propagate prompt deletes to every worker and pod by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38434
- fix(anthropic_adapter): carry web search cost into /v1/messages breakdown headers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38439
- fix(ui): show custom technical keywords on every router whose scorer runs by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38451
- fix(e2e): move the vertex realtime suite off the retired Live preview model by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38454
- feat(newrelic): per-team cost and usage metrics via team callbacks by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/37610
- fix(ui): carry a preset's per-tier litellm_params through the prefill by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38453
- fix(e2e): size the mid-conversation-system cache prefix above the minimum deterministically by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38468
- fix(e2e): disable thinking on the gemini chat cost test instead of racing its budget by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38469
- feat(ui): put the auto-router savings hero on a spend rail and a four-tile row by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38470
- feat(ui): toggle internal health check visibility in request logs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38391
- fix(mcp): canonicalize bearer scheme on bridge egress by @daniel-meismer-zocdoc in
  https://github.com/BerriAI/litellm/pull/38398
- refactor: clean up fresh tech debt from 2026-08-27 window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38484
- fix(exception_mapping_utils): map unmapped exceptions when model and provider are unset by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38496
- fix(ui_sso): resolve highest privilege Entra app role, not first in claim by @imranismail in
  https://github.com/BerriAI/litellm/pull/36728
- fix(proxy): regenerate lazy OpenAPI snapshot and guard it in CI by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38410
- feat(ui): add cache hit/miss filter to Request Logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38432
- fix(bedrock): sign rerank requests with the shared header-filtered SigV4 helper (internal copy of #36462) by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38093
- fix(bedrock): sign rerank requests with the shared, header-filtered SigV4 helper by @noahnistler in
  https://github.com/BerriAI/litellm/pull/36462
- fix(ui): order the auto-routers table newest first so a new router lands on page one by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38545
- feat(ui): run the Anthropic Family preset's reasoning tier on Opus 5 at high thinking by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38490
- build(ui): bump nginx to 1.31-alpine by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38541
- feat(otel): support per-team/per-key service.name for OTel v2 destinations by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38532
- test(e2e): de-flake the cost-header cache read and the router fallback control by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38435
- feat(gemini): day-0 support for gemini-3.5-transcribe and transcribe-live by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38540
- feat(health): opt-in model-group allowlist for background health checks and health-check routing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38539
- fix(mcp): keep upstream OAuth Authorization when jwt signer hook injects one on tools/call by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38555
- fix: suppress misleading register_model unresolved-cost warnings for entries without custom pricing by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38542
- feat(proxy): opt-in budget rollover carrying overage into the next window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38514
- fix(auth): skip guaranteed-miss team lookup for the litellm-dashboard sentinel by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38471
- fix(key_management): allow /key/update to keep or shrink MCP server grants the key already holds by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38463
- fix: keep schema reconciliation from fighting a partitioned LiteLLM_SpendLogs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38452
- fix(ui): open select popups below the trigger instead of over it by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38554
- fix(realtime): bill trailing audio when a Gemini transcribe Live session closes by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38563
- test(e2e): cover key generate and update on the Admin UI path by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38448
- chore: bump litellm-enterprise 0.1.60 -> 0.1.61, litellm-proxy-extras 0.4.89 -> 0.4.90 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38566
- fix(ui): let the paginated search select keep what the user types by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38475
- fix(otel): anchor MCP tool-call spans to the gateway's own trace, link the client's context by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38317
- fix: roll up the open deflake fixes for the MCP logging queue, PTU rollup, license gate, and pricing test isolation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37833
- fix(model_prices): rolling registry audit - verified models and rates for Novita, DeepInfra, W&B, Bedrock Sol, Gemini,
  Fireworks, Azure gpt-5.6, Mistral, Together by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38207
- test(together_ai): assert fail-open supported params for models missing from the registry by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38487
- test(e2e): let the together tool tests accept parallel calls by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38567
- feat(mcp): let a resolved OAuth token target a custom upstream header by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38456
- feat(together_ai): map reasoning_effort per model class by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38263
- feat(dashscope): support qwen-image-3.0 and qwen-image-3.0-pro image generation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38449
- fix(cost): apply Together AI cache read pricing and per-model registry rates by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38280
- fix(guardrails): forward aws_external_id when the bedrock guardrail assumes a role by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38376
- fix(transcription): synthesize srt/vtt output for adapters without native subtitle formats by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38561
- fix(streaming): preserve provider service-tier metadata so Vertex flex streams bill at flex rates by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38458
- fix(realtime): bill Gemini Live native-audio output tokens at the audio rate by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38457
- fix(anthropic): carry tool_reference tool results through the guardrail translation round trip by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38465
- fix(anthropic-adapter): pass provider-native and OpenAI-format tools through on /v1/messages by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38431
- test(e2e): serve the vision image from our own fixture by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38575
- feat(together_ai): add zai-org/GLM-5.3-Flash to the model registry by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38486
- fix(ui): stop server-searched comboboxes from clobbering picks and queries by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38574
- feat(model_prices): let a map entry declare its exact reasoning_effort levels by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38481
- fix(anthropic): carry the adaptive effort tier to every bridged Claude target by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38533
- feat(alerting): add native Microsoft Teams alerting destination by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38367
- chore(proxy): resync the generated API artifacts with the current models by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38587
- fix(router): reject complexity-router settings written outside complexity_router_config by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38570
- feat(ui): session-level cache observability in request logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38442
- fix(ui): link Virtual Keys hint through the migrated /ui route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38596
- fix(anthropic): carry the effort tier only where the target declares reasoning_effort by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38592
- fix(presidio): chunk oversized text before /analyze so large content blocks do not fail by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38483
- fix(logging): stop stream-based log collectors classifying INFO logs as errors by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38476
- feat(ui): dry-run an auto-router config against the backend before saving it by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38595
- fix(guardrails): add fail-open mode to CrowdStrike AIDR guardrail by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38568
- fix(router): copy instead of mutating caller metadata when scrubbing fallback stamp keys by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38586
- feat(proxy): opt-in enforce_fallback_model_access authorizes router fallbacks against the calling key by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38572
- fix(langfuse): warn and drop invalid LANGFUSE_TRACING_ENVIRONMENT instead of failing requests by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38582
- fix(tencent): route thinking through extra_body in chat completions by @FelipeRodriguesGare in
  https://github.com/BerriAI/litellm/pull/38100
- test-check-commits by @nickhac in https://github.com/BerriAI/litellm/pull/36344
- feat(proxy): dry-run a real request body on /auto_router/test_routing by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38590
- fix(shadow_eval): refuse a judge model that also serves one of the arms it grades by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38589
- fix(anthropic): resolve /v1/messages effort tiers through the capability owner by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38492
- fix(router): fall over on raised mid-stream errors in /v1/messages streams by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38606
- feat(models): add daily Together AI model registry sync script and workflow by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38257
- feat(ui): the model and wire layer for operator-defined auto-router tier sets by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38602
- fix(moonshot, together_ai): send the reasoning effort Kimi K3 accepts by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38611
- fix(ui): one-click theme toggle and matching Docs/Blog styling in the top bar by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38601
- feat(proxy): opt-in flags to require rpm/tpm on model and project create by @ansh-agrawal in
  https://github.com/BerriAI/litellm/pull/36514
- fix(exceptions): keep a refused connection an APIConnectionError by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38624
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38616
- fix(anthropic): drop and self-heal empty thinking blocks on /v1/messages by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38625
- fix(anthropic): handle per-level reasoning_effort flags without supports_reasoning by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38618
- fix(complexity_router): route client housekeeping calls to the cheapest tier by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38598
- test: fix staging CI regressions from #38182, #38144, #38265, #37962, and #37969 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38304
- feat(spend): report prompt caching savings as total and gateway-attributed by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38134
- fix(proxy): let llm_api virtual keys read /model_group/info by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38662
- feat(ui): edit the auto-router tier set with custom classifier-defined tiers by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38603
- fix(proxy): count tools, system, and Anthropic image and document blocks in the count_tokens fallback (internal copy
  of #36671) by @mateo-berri in https://github.com/BerriAI/litellm/pull/38657
- test: refresh the suites that drifted from langfuse and OpenAI's retired Assistants API by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38637
- test(e2e): unskip four tests whose blockers no longer hold by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38640
- feat(proxy): add paginated GET /public/v1/model_hub by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38636
- refactor(ui): type search tool params from the generated schema by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38633
- feat(a2a): semantic search over the agent registry via GET /v1/agents?query and an agent_search MCP tool by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38609
- fix(model_prices): add bedrock_mantle gpt-5.5/5.4 272K tiers, align sol with AWS invoice by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38615
- fix(ui): keep the usage filter visible when the caller's scope is empty by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38581
- fix(registry): add Gemini Omni 1.1 Flash, xAI grok-imagine image models, Mistral cache-read pricing, GLM 5.3 Flash +
  Kimi K2.7 Code entries by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38560
- fix(logging): preserve null end user in callbacks by @yucheng-berri in https://github.com/BerriAI/litellm/pull/38642
- test: close mutation-testing gaps in container, skills and openai-like config factories by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38677
- fix: enforce MCP toolsets attached to a team, org, or internal user by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38488
- fix(tests): drain the global logging worker in RAG aquery billing tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38653
- chore(techdebt): type new signatures and drop slop comments from the last 24h by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38644
- feat(auto_router): write and preview the classifier prompt an edited tier set sends by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38605
- fix(proxy): price the /v1/messages cost header by the deployment model, not the client alias by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38691
- fix(streaming): preserve provider model for cost calculation by @aaaaaandrew in
  https://github.com/BerriAI/litellm/pull/38656
- feat(models): sync together_ai model registry by @github-actions[bot] in https://github.com/BerriAI/litellm/pull/38694
- test(e2e): cover Together reasoning_effort=none, json_schema, and cache-read pricing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38697
- fix(model_info): map supports_parallel_function_calling into ModelInfo by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38692
- test(litellm_utils_tests): give the aiohttp transport tests teeth by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38066
- fix(proxy): use default_factory for _BudgetCascade.rollover_caps by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/38687
- feat(guardrails): add Lakera v2 skip-message honoring and advisory (inject_system_message) mode by @deepanshululla in
  https://github.com/BerriAI/litellm/pull/34940
- fix(router): drop a tier param the routed target cannot take by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38622
- fix(router): scrub fallback stamp keys in place and strip them at the proxy boundary by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38690
- fix(shadow-eval): validate Anthropic SDK judge credentials by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38701
- feat(ui): run the Lite preset's medium and complex tiers at their documented efforts by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38482
- chore: drop stray learnings.md workflow note from CLAUDE.md by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38704
- fix(spend): remove the proxy-wide autorouter savings baseline override by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38700
- fix(router): tier-pinned reasoning_effort supersedes client effort carriers by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38698
- fix(proxy): reset a key's budget-window counters on spend reset by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/38686
- feat(shadow_eval): measure both arms' cost so a job reports what the router would have saved by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38631
- fix(gpt-5): stop forwarding temperature and top_p to reasoning models that reject them by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38593
- fix(streaming): report response_cost and Anthropic citations from stream_chunk_builder by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38696
- feat(ui): make provider logos readable in dark mode by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38588
- feat(terraform): resource and data source parity with the community provider by @shivamrawat1 in
  https://github.com/BerriAI/litellm/pull/38158
- test(shadow_eval): configure the anthropic sdk judge in the funnel-seed test by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38717
- fix(ci): fall back to github.token when the GH_TOKEN secret is unset in the Together sync workflow by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38695
- feat(terraform): add litellm_jwt_key_mapping resource by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38714
- feat(terraform): coverage-enforcing CI gate against the latest OpenAPI spec by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38710
- fix(terraform): refresh jwt key mapping allowlist entries now that the resource is merged by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38720
- fix(guardrails): record post_call scans on native /v1/messages streams by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38713
- chore(deps): raise RestrictedPython floor to 8.5 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38715
- fix(proxy): trigger async_pre_call_hook on POST /v1/files uploads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38607
- test(responses): adapt temperature tests to the gpt-5 reasoning validation by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38748
- fix(router): pin batch, file, and fine-tuning job ids to their owning model group on fallback by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38742
- fix(bedrock): map real batch record counts and guard zero-count retire by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38744
- fix(aws): forward aws_external_id in Bedrock embeddings and SageMaker credential loading by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38727
- fix(aws): build every AWS endpoint and ARN from the region's partition (aws-cn, aws-us-gov) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38747
- refactor(types): replace Any with real types across 178 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38501
- feat(hosted_vllm): add vLLM-Omni videos API by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/38148
- fix(databricks): derive OAuth token URL from workspace origin by @ump45nose in
  https://github.com/BerriAI/litellm/pull/35940
- test(e2e): add logging e2e coverage (s3_v2, gcs_bucket, team langfuse callback, datadog failure) by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38552
- fix(batches): fill a managed batch page past rows that will not parse by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38738
- fix(proxy): tag routing misses proxy-merged tags when chat requests carry litellm_metadata by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38739
- fix(health): honor allow_requests_on_db_unavailable in readiness probe by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37640
- feat(mcp): support asymmetric (RS256) signing for MCP gateway session tokens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38728
- fix(ui): make code blocks follow the theme in dark mode by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38771
- perf(rust): use pythonize for bridge serialization by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/38764
- fix(policy): let the AI policy suggester drop sampling params its model refuses by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38594
- feat(ui): link team and key model chips to the models page filtered to that group by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38626
- fix(ui): make the logs JSON viewer follow the theme in dark mode by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38778
- chore: bump litellm-enterprise 0.1.61 -> 0.1.62, litellm-proxy-extras 0.4.90 -> 0.4.91 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38779
- refactor: clean up tech debt that landed on 2026-08-29 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38743
- fix(managed resources): let keys with no user_id or team_id read their own batches and files by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/34849
- fix(proxy): pin model reconcile read to the writer DB so /model/new does not 500 under read replica lag by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38580
- fix(ui): restore the reopen control for the log drawer's trace sidebar by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38782
- fix(azure): use /openai/v1 image routes for v1, preview and latest api versions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38285
- fix(soniox): align synthesized SRT/VTT cues to real speech timing by @dan2k3k4 in
  https://github.com/BerriAI/litellm/pull/34440
- fix(bedrock): route all cohere.embed models to the cohere embedding config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38670
- feat(mcp_gateway): add RFC 7662 introspection for gateway session tokens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38726
- fix(headroom): resolve CCR retrieval on streaming /chat/completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35017
- fix: bound Hugging Face config fetch and keep embedding tests off the network by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38752
- feat(vertex-ai): add veo 3.1 lite model metadata by @emerzon in https://github.com/BerriAI/litellm/pull/30782
- feat(proxy): cyberark conjur secret manager configuration via Admin UI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38445
- ci: build the benchmark environment outside the CodSpeed runner by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38426
- fix(proxy): give every `requests` call a timeout so a silent server cannot hang the caller by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38234
- fix(batches): aggregate reasoning tokens and per-line pass/fail counts by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/37208
- fix(ui): allow in-place editing of classifier numeric inputs by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38803
- fix(anthropic): emit signature-only thinking blocks on the /v1/messages bridge by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38809
- fix(ui): keep a deleted-from search query instead of blanking the box by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38830
- fix(proxy): run SMTP send_email off the event loop with a connection timeout by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38473
- feat(budgets): enforce shared budgets on model access groups by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38784
- feat(vertex_ai): support gemini-3.5-transcribe on /v1/audio/transcriptions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38740
- fix(anthropic_endpoints): serialize dict-detail HTTPExceptions on /v1/messages like sibling surfaces by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/38741
- fix(proxy): count auto-router classifier cost in savings and benchmarks by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38835
- feat(proxy): add LiteLLM_BudgetWindowSpend table for per-window budget spend by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/35854
- feat(policy_engine): execute post_call guardrail pipelines on streaming responses by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38788
- fix(models): registry audit: new Together/Fireworks/Gemini/Mistral/xAI models, xai retirement repricing, bedrock
  grok-4.6 caching, deprecation dates by @mateo-berri in https://github.com/BerriAI/litellm/pull/38804
- feat(proxy): maintain per-window budget spend rows in the spend writer by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/35886
- perf(proxy): read budget-window spend from the maintained window table by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/35887
- fix(together_ai): stop writing context_length as max_output_tokens in the serverless sync by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38820
- fix(openai): flatten top-level anyOf/oneOf/allOf in Responses API tool schemas by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38792
- fix(anthropic): cap reasoning_effort thinking budget below max_tokens on /v1/messages by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38836
- fix(azure): flatten top-level tool schema combinators for Azure Responses GPT-4-family deployments by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38837
- chore: rebuild Admin UI bundle for the next release by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38846
- fix(proxy): list all non-team models for users with an empty model list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38249
- fix(guardrails): stop Lakera monitor mode forwarding unmasked PII on Responses-API bodies by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38841
- feat(mcp): bulk-import Anthropic MCP connectors via API and admin UI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38444
- feat(ui): set a model access group's shared budget from the dashboard by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38843
- fix(ui): drop stray text next to Close in the model connection test dialog by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38852
- feat(helm): make extra ingress paths configurable in the componentized chart by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35700
- fix(otel/v2): detach credential-routed tenant spans into their own trace by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38847
- test(e2e): stop the reliability fallback tests flaking on gpt-5.5's reasoning budget by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38833
- test(e2e): retry upstream-saturation failures in the claude CLI driver by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/38850
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38805
- fix(proxy): emit timing headers and overhead for /v1/messages and /v1/responses by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38840
- fix(tests): derive the no-cache-read-rate savings baseline from the model map by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38863
- chore(typing): clear Any seams across 47 files, ratchet basedpyright ceilings -3,302 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/37778
- chore(typing): clear 1.2k basedpyright Any errors across 16 hotspot files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/36722
- feat(bedrock): honor streaming buffer/sampling config for unbuffered post_call scans by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38722
- feat(cli): set ENABLE_TOOL_SEARCH=true for lite claude by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38942
- fix(proxy): deliver budget alerts on webhook-only alerting and accept ALERTING_WEBHOOK_URL by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38441
- docs(claude.md): require tests to check behavior, not code structure by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38772
- chore(newrelic): cover static default_team_settings per-team routing by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38857
- fix: update stale source URLs and deprecation dates in model cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38801
- feat(ci): close duplicate issues after a 3-day grace period by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/38381
- docs(proxy): clarify spend semantics on /v2/user/info and /user/daily/activity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38883
- fix(guardrails): configure Prompt Security file timeout policy by @davida-ps in
  https://github.com/BerriAI/litellm/pull/38083
- fix(bedrock): stop duplicating Converse config blocks inside inferenceConfig by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38993
- fix(guardrails): exclude images from HiddenLayer v1 scans by @Ashton-Sidhu in
  https://github.com/BerriAI/litellm/pull/29210
- feat(spend_tracking): persist router metadata in spend logs for internal router models by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39001
- fix(vertex_ai): graft default vertex path when api_base has a version-only path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38986
- fix(proxy): allow unblocking customers via /customer/update by @cat0825 in
  https://github.com/BerriAI/litellm/pull/34696
- feat(openai): support workload identity federation (OIDC token exchange) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38995
- fix(otel): emit cache token counts on OTel v2 LLM spans by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38716
- feat(proxy): add /v1/responses/input_tokens token counting endpoint by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38997
- fix(docker): bump wolfi-base for glibc 2.44 and pin apk python to 3.13 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38917
- fix(docker): bump wolfi-base for glibc 2.44 and pin apk python to 3.13 in migrations image by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38973
- feat(friendli): add zai-org/GLM-5.3-Flash model pricing by @Lee-Si-Yoon in
  https://github.com/BerriAI/litellm/pull/38880
- chore(techdebt): clear fresh debt from the 2026-08-29 and 2026-08-30 windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38884
- fix(bedrock): surface Nova Sonic user transcripts, speech events, and usage in realtime API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38597
- fix(guardrails): carry Anthropic url image sources through to guardrails by @samtsai15 in
  https://github.com/BerriAI/litellm/pull/38940
- feat(friendli): add zai-org/GLM-5.3 model pricing by @Lee-Si-Yoon in https://github.com/BerriAI/litellm/pull/38881
- fix(router): apply model renames to the in-memory deployment list by @yatishgoel in
  https://github.com/BerriAI/litellm/pull/38479
- test(e2e): cover SCIM token creation and SCIM API auth in the Admin UI suite by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39027
- feat(gigachat): add native API passthrough routes with spend logging by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38913
- feat(gigachat): add passthrough gigachat route by @KnyazSh in https://github.com/BerriAI/litellm/pull/25886
- feat(complexity-router): add classification_mode to skip classifier on continuation turns by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38861
- fix(proxy): preserve model table columns on master key rotation by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38878
- fix(speech): stop forwarding response_format as a chat param for Gemini TTS by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38819
- fix(proxy): return 200 from /model/block and /model/unblock instead of 500 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38873
- feat(complexity_router): escalate oversized prompts to a tier that fits before dispatch by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38844
- feat(shadow_eval): target teams and users so JWT-auth traffic can be evaluated by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39015
- fix(anthropic_messages): drain upstream in a detached pump so client … by @nuernber in
  https://github.com/BerriAI/litellm/pull/36008
- refactor(proxy): bound the budget window seed by time instead of request ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38851
- fix(proxy): ship psycopg so partitioned SpendLogs detection actually runs by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/38994
- test(e2e): assert user-observable behavior instead of DOM structure by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39016
- build(rust): configure native extension profiles by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39020
- fix(ui): keep litellm_credential_name from LiteLLM Params JSON when no credential is selected by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39005
- Revert "fix(ui): keep litellm_credential_name from LiteLLM Params JSON when no credential is selected" by
  @yassin-berriai in https://github.com/BerriAI/litellm/pull/39046
- fix(auth): quiet malformed virtual key rejections to stdout by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38838
- fix(proxy): wire team-level logging callbacks into passthrough endpoints by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38979
- feat(complexity_router): opt-in modality-based capability routing for image requests by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39032
- fix(ui): let the auto-router scoring tier list follow the theme by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39040
- feat(ui): auto-router controls for context-window escalation by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39054
- fix(redis): coerce env var string types and fix param discovery through decorator wrappers by @koladefaj in
  https://github.com/BerriAI/litellm/pull/30644
- feat(key management): show budget window usage on /key/info by @Thijmen in
  https://github.com/BerriAI/litellm/pull/37044
- fix(websearch): reject invalid explicit search tool selections by @georgeatparallel in
  https://github.com/BerriAI/litellm/pull/38113
- feat(shadow_eval): compare several auto-routers on one job's sampled traffic by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39028
- fix(speech): honor pcm/wav response_format for Gemini TTS and reject unsupported containers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38868
- fix(proxy): match /v1/audio/speech content-type to the returned audio format by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38798
- test(e2e): drop the two mgmt registry cells no shared-proxy test can cover by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39055
- feat(ui): one classification frequency picker for complexity auto-routers by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39042
- test(e2e/ui): automate 8 manual QA checklist flows by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39025
- fix(key_management): allow non-admin key_type preset transitions on /key/update by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39051
- chore(typing): clear 1.1k basedpyright Any errors across 53 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38796
- fix(openai): forward reasoning_effort for unknown model aliases instead of failing closed by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39065
- test(e2e-ui): poll credential availability before Test Connect to deflake multi-instance runs by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39073
- feat(ui): modality routing toggle on the auto-router create and edit forms by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39059
- fix(proxy): include litellm_model_table in GET /v2/team/list by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39045
- fix(bedrock): mask signed request headers in guardrail debug log by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39044
- fix(bedrock): forward aws_external_id in files and batches credential loading by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39066
- fix(mcp): persist alias MCP grants verbatim instead of rewriting to local server ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39119
- fix(responses): json-encode object tool call arguments in the chat completions bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35417
- fix(cost): bill OCR annotation pages via annotation_cost_per_page by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38985
- fix(policy_engine): restore request guardrails list after pipeline allow by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39038
- fix(embeddings): omit encoding_format when the client omits it on OpenAI-compatible calls by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38774
- test: deflake MCP registry state, savings cost map, and MCP identity env reload tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38891
- feat(helm): add Argo CD PreSync hook and rollout strategy knobs to the componentized chart by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39112
- fix(registry): veo 3.1 pricing tiers + roll up open registry PRs (glm-5.2, Qwen3.8-Flash, gemma-4-31b, scribe_v2,
  fireworks/databricks deepseek v4) + deprecation dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38990
- test(ui): budget DOM-structure assertions in dashboard tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39082
- test(ui): assert DataTable behavior instead of DOM structure by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39084
- test(ui): query the screen instead of the render result by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39085
- fix(ui): stop checkboxes stretching to the full width of a form field by @yatishgoel in
  https://github.com/BerriAI/litellm/pull/39108
- chore: bump litellm-enterprise 0.1.62 -> 0.1.63, litellm-proxy-extras 0.4.91 -> 0.4.92, litellm 1.100.0 -> 1.101.0 by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/39140
- revert: restore search tool fallback when no router is configured by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39146
- test(websearch): register configured search tool in pre-request hook test by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39074
- feat(proxy): default to the v2 migration resolver, keep v1 as an opt-out by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/31125
- build(deps): bump browserslist to 4.28.8 to clear osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39142
- fix(ui): render the skill detail page with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39130
- feat: add Azure AI DeepSeek V4 Flash 0731 pricing by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39023
- fix(streaming): keep response id stable across streamed chunks by @Timik232 in
  https://github.com/BerriAI/litellm/pull/38106
- test(e2e/ui): cover the Budgets page create, edit and delete flows by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39052
- feat(dashscope): add QwenCloud and Qwen AI Platform provider aliases by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39149
- fix(bedrock): forward native structured outputs on Invoke instead of silently inlining the schema by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39070
- test(e2e/ui): cover creating, testing and deleting a guardrail by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39053
- refactor(types): replace Any with precise types across 73 modules by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39104
- feat(models): add Claude Fable 5.1 across Anthropic, Bedrock, Vertex AI, and Azure AI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39148
- feat(guardrails): add Alice guardrail by @seanyasno-af in https://github.com/BerriAI/litellm/pull/38898
- test(e2e/ui): cover the Logs page filter drawer by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39056
- test(e2e/ui): stop the suite failing on things that are not regressions by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39063
- test(e2e/ui): cover the team Settings tab by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39058
- test(e2e/ui): cover the Usage page activity tabs by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39061
- fix(ui): render the guardrail garden detail page with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39131
- fix(responses): tool call id shape breaks gpt-5 -> claude fallback conversations by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39144
- fix(openai): drop tool_choice when request has no tools on chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39147
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39141
- test(ui): pick select options by role instead of by text by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39175
- feat(cost): support time-based off-peak pricing in cost calculation by @Srivatsa03 in
  https://github.com/BerriAI/litellm/pull/31725
- fix(openai): flatten top-level tool schema combinators on chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38839
- fix(s3): bound s3 object keys and download filenames for long Responses API ids by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39164
- revert: default the proxy back to the v1 migration resolver by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39178
- fix(prometheus): bound requested_model label cardinality on client failure paths by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39136
- feat(ui): add search to the Agent Hub tab and admin agents table by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39155
- fix(anthropic): fix response_format for claude-fable-5-1 on Vertex AI and Bedrock by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39184
- fix: keep litellm_credential_name from LiteLLM Params JSON and gate stored credential attach to proxy admins by
  @yassin-berriai in https://github.com/BerriAI/litellm/pull/39047
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39186
- test: exempt MockTransport request-shape embedding tests from VCR replay by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39185
- fix(ui): render the logs Tools panel with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39129
- fix(proxy): default max_idle_connection_lifetime to 60s on DB URLs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39134
- fix(mcp): follow tools/list pagination from upstream servers by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39172
- fix(proxy): resolve router model aliases in /utils/supported_openai_params by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39000
- fix(azure): flatten top-level tool schema combinators on Azure chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38870
- fix(bedrock): route streamed responses-API output through the unified guardrail by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38734
- fix(ui): hide model write affordances from view-only admin sessions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38872
- fix(cli): quote the Claude Code apiKeyHelper for cmd.exe on Windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39174
- fix(logging): guarantee max_parallel_requests slot release when streaming logging fails by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39093
- feat(alerting): slack alerts for per-user daily/monthly spend thresholds and spend anomaly detection by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38438
- fix(docker): add public Wolfi apk repo to runtime image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39033
- fix(router): keep order fallback on the requested order level by @emerzon in
  https://github.com/BerriAI/litellm/pull/38969
- test(e2e): cover retry-on-timeout and the context-window fallback by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39197
- fix(budget): reject known estimates over remaining budget under fail_closed_budget_enforcement by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39214
- fix: stop a cleared Team field from blocking personal key creation by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39206
- test: record each e2e test's source location in the JUnit report by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39209
- feat(router): fall back on anthropic safeguard refusals on /v1/messages by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39157
- fix(proxy): report requested model on Anthropic streaming message_start by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35816
- fix(helm): reuse the generated master key Secret on helm upgrade by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39219
- fix(mcp): report per-server outcomes in aggregate REST tools/list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39232
- fix(cost-map): retry transient boot fetch failures and recover config deployments dropped by a stale cost map by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39230
- perf(scim): resolve group members with one user table read per member by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39228
- fix(docker): install bedrock-realtime extra in monolith proxy images by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39223
- fix(aiohttp_transport): map transport-internal CancelledError to a retryable ConnectError by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39240
- fix(bedrock): gate Converse cachePoint emission on model prompt caching support by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39210
- fix(datadog_llm_obs): send tool calls, tool results and cache tokens in DD's own fields by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39222
- feat(prometheus): expose per-key and per-team rate limit allowed and used gauges by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39236
- feat(scim): add placeholder listing and merge so a shadowed account can be healed by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39231
- fix: normalize provider-specific cache token fields in OTel v2 usage by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39202
- fix: stop deployment default API key limits leaking into provider requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39211
- fix(proxy): keep passthrough logging metadata and model_info dicts when team callbacks are wired by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39216
- fix(guardrails): deliver modify_response block as valid SSE on streaming chat and Responses by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39036
- fix(search): forward search-tool params through the router, complete Parallel AI v1 param mapping by @jliounis in
  https://github.com/BerriAI/litellm/pull/37883
- fix(bedrock): stop Converse crashing on bearer-token auth without SigV4 credentials by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39166
- fix(policy_engine): apply post_call pipeline text rewrites on streams by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39233
- fix(docker): install saml extra in litellm-backend image by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/39291
- fix(guardrails): run apply_guardrail-only providers in logging_only mode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39297
- feat(gemini): day-0 pricing for gemini-3.8-flash by @mateo-berri in https://github.com/BerriAI/litellm/pull/39340
- fix(vertex): avoid duplicate DeepSeek OCR model namespace by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39194
- feat(streaming): carry final response cost on streamed usage by default by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39069
- fix(rerank): map provider errors with the resolved provider on sync and async paths by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39176
- test(e2e): read JUnit properties off the real collected pytest Item by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39246
- feat(proxy): configurable display_name for the Anthropic-shaped /v1/models listing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39238
- fix(helm): scale the classic chart's HPA out at the documented 60 percent CPU by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35975
- fix(gemini): return enabled thinking content by default by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39160
- fix: run access group key sync UPDATEs on the writer, not the read replica by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39128
- fix(models): registry audit 2026-09-01: openai realtime and long-context tiers, mistral aliases, voyage, xai,
  fireworks, together, scaleway, azure ai, govcloud, azure gov, cloudflare whisper, deprecation dates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39170
- fix: apply optional_pre_call_checks and reject unsupported router settings on /config/update by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39249
- fix(vector_stores): s3 vectors search router bypass + rag query config drop + ui error swallow by @michelligabriele in
  https://github.com/BerriAI/litellm/pull/34788
- fix(models): key Azure DeepSeek V4 Flash 0731 by its Foundry catalog id by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39341
- fix(deps): raise the tornado and pypdf floors for six new advisories by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39188
- fix(headroom): stop re-compressing retrieved CCR content in client tool loops by @QuantumBreakz in
  https://github.com/BerriAI/litellm/pull/38591
- feat(agentcore-a2a): derive runtime session id from A2A message.contextId by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39371
- fix(proxy): share per-model budget counters across replicas through the spend counter cache by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39375
- fix(proxy-extras): give prisma migrate deploy its own timeout budget by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39365
- fix(proxy): route container create and list through model_list deployments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39220
- test(build): validate release wheel contracts by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39021
- refactor(rust): extract domain-neutral Python interop by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39026
- refactor(rust): standardize the core Error type by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39331
- fix(ui): preserve full AgentCore runtime ARN in agent edit form by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39382
- feat(ui): update OpenAI preset model tiers by @tin-berri in https://github.com/BerriAI/litellm/pull/39396
- fix(router): resolve realtime session model to routed deployment by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36811
- fix(security): restrict and validate file uploads at /v1/files and /upload/logo by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39379
- feat(auth): enforce configurable password policy and SSO-only login by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39381
- fix(agents): redact secret litellm_params fields from all /v1/agents responses by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39389
- fix(otel): stamp Langfuse root observation input and output from the request task by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39369
- fix(guardrails): track and tear down presidio sibling callbacks on delete and update by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39271
- fix(spend): keep every-deployment scope on gateway cache-injection marks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39241
- fix(proxy/db): keep prisma predicates from raising TypeError under a mocked prisma module by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39253
- fix(proxy): word database 503s by whether the fault is transient by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39256
- refactor(utils): remove the dead get_api_key provider-key resolver by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39260
- feat(mcp): semantic tool search for the native MCP Gateway by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39404
- fix(logging): redact credential query params from the uvicorn access log by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39293
- feat(model_prices): add meta/muse-spark-1.3 and its contributor tier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39417
- refactor(core): move audio transcription into core by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39126
- fix(proxy): build coordination Redis from REDIS_* env vars unconditionally by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39410
- test: add interactive Rust Python parity harness in https://github.com/BerriAI/litellm/pull/39419
- test(proxy): verify NO_DOCS/NO_REDOC/NO_OPENAPI restrict every doc surface by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39378
- test(bedrock): accept the router kwarg in the knowledge base search fake by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39420
- refactor(python-bridge): split routes and add shared function tracing by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39031
- fix(python-bridge): harden sync and async execution boundaries by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39332
- refactor(python-bridge): declare sync and async routes once by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39333
- feat(python): unify Rust opt-in and bridge policy by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39334
- feat(router): add heuristic v2 complexity routing by @tin-berri in https://github.com/BerriAI/litellm/pull/39276
- fix(anthropic): upgrade legacy thinking to adaptive on adaptive-only Claude models for chat, Bedrock Converse, Invoke,
  Vertex AI, and Databricks by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39159
- fix(proxy): mark session/SSO/SAML cookies Secure behind a TLS-terminating reverse proxy by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39391
- fix(bedrock): honor BEDROCK_MANTLE_API_BASE on bedrock/mantle messages and chat URLs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39364
- fix(bedrock): strip client_metadata from converse additionalModelRequestFields by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35967
- chore(techdebt): clear fresh debt from the 2026-08-31 and 2026-09-01 windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39091
- fix(mcp): cap tools preview and test-connection at the listing timeout and name the unreachable upstream by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38791
- fix(hosted_vllm): forward truncate_prompt_tokens on rerank requests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39363
- fix(messages): drop cache_control ttl on non-Anthropic /v1/messages passthrough by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39355
- fix(bedrock_mantle): carry per-request AWS credentials into chat completions SigV4 signing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39362
- feat(router): add a hybrid classifier that defers near tier boundaries by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39403
- fix: recover the v2 migration resolver from concurrent migrate deploy deadlocks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39187
- fix(ollama_chat): stamp finish_reason tool_calls when tool calls streamed before the done chunk by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39010
- fix(router): route Claude Code subagents through session router by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39239
- fix(responses): keep namespace tools intact when a guardrail returns them unchanged by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39366
- fix(vector-store): resolve embedding credentials per request by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/38936
- test(e2e/ui): give the seeded users passwords that pass the default password policy by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39442
- fix(http_handler): honor HTTP(S)_PROXY / NO_PROXY when force_ipv4 uses the httpx transport by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39443
- fix(proxy): stop leaking internal exception details to clients by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39380
- fix(guardrails): forward mode and streaming params to crowdstrike_aidr handler by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39317
- fix(mcp): gate the connect-time OBO pre-flight on the key's allowed servers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39447
- fix(responses): keep provider response headers in streaming logging callbacks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38131
- fix(mcp): fence an outbound-token write against an overlapping invalidation by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35398
- feat(cli): pre-fill the SSO verification code in the browser when the proxy allows it by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39428
- fix(ui): paginate request logs by session groups server-side by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39257
- feat(proxy): serve the auto-router preset catalog at runtime by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39412
- docs: define Rust Python harness structure by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39456
- fix(guardrails): apply PUT /guardrails/{id} to the serving worker immediately and reject invalid configs with 422 by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38877
- test(responses): expect the 404 OpenAI now returns for an unknown model by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39457
- fix(guardrails): skip streaming guardrail rounds that re-scan cleared output by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39386
- fix: keep litellm importable on Python 3.10 and guard 3.11-only typing imports in CI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39448
- fix(proxy): keep SpendLogs and callback session ids in sync when the request has none by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39450
- feat(router): arm safeguard-refusal fallback on generic chains when no content-policy list exists by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39274
- feat(azure): support credential chain for storage by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39229
- chore(crowdstrike): expect the deduped end-of-stream scan in crowdstrike cadence test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39467
- fix(model_armor): handle Anthropic Messages and Responses streams in post_call by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39181
- test: add OCR python-to-rust test parity ledger (WIP) in https://github.com/BerriAI/litellm/pull/39434
- feat(complexity_router): opt-in modality override of a kept session-affinity pin by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39454
- feat(datadog_llm_obs): cost tag dimensions, router decision fields, reasoning token metric, redaction gating by
  @yucheng-berri in https://github.com/BerriAI/litellm/pull/39402
- test(rust-python-harness): wire existing e2e SDK tests into the matrix in
  https://github.com/BerriAI/litellm/pull/39463
- fix(mcp): never exchange the LiteLLM virtual key as the upstream subject token by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39446
- test: add mistral ocr transformation parity coverage in https://github.com/BerriAI/litellm/pull/39482
- test(vector-store): accept embedding_executor in the Bedrock KB hook fake handler by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39472
- refactor(s3_vectors): embed search queries through the shared vector store executor by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39474
- fix(xai): bill from the cost xAI reports instead of recomputing it (internal copy of #36281) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39441
- feat(ui): add 1M context auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/39490
- fix(ui): stop the create team form resetting organization and models by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39476
- fix(ui): read the preset catalog at runtime in the dashboard tests by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39478
- fix(sso): resolve multi-valued role claims to the highest privilege role by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39480
- fix(guardrail): hide-secrets playground redaction and guardrail telemetry by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39398
- fix(test): drop the duplicate embedding_executor arg in the Bedrock KB fake handler by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39502
- fix(ui): keep Virtual Keys list state in the URL so it survives leaving the page by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39481
- fix(proxy): 404 a credential delete that matched nothing, and raise instead of return by @eeshsaxena in
  https://github.com/BerriAI/litellm/pull/36260
- fix(proxy-extras): only spend a migrate-deploy attempt when a pass made no progress by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39506
- feat(cli): enable Claude Code gateway model discovery by default in lite claude by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39445
- fix(docker): bump nginx runtime to 1.31.5-alpine3.24 and pin digest by @rakeshrepository in
  https://github.com/BerriAI/litellm/pull/39561
- fix: 1.99.0-rc2 UI bug batch (empty org on key create, session pagination, access group rename/delete) by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/39436
- feat(auto-router): support classifier reasoning effort by @moe-berri in https://github.com/BerriAI/litellm/pull/39372
- fix(ui): replace the key detail URL entry when a virtual key is rotated by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39471
- test(timeout): time out against the local fake endpoint instead of api.openai.com by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39583
- test(harness): add OCR parity with migration strategy runners by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/38765
- fix(databricks): strip thinking_blocks and reasoning_content from outbound messages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39409
- test(ocr): record provider fixtures in the migration harness by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39425
- feat(ui): keyset-paginate request logs by session trace by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38794
- fix(proxy/db): translate libpq sslrootcert and verify-* into Prisma's strict TLS params by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39563
- fix(agents): keep the published agent in public_agent_groups by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39554
- fix(mcp): scope allow-all servers to virtual keys by @tin-berri in https://github.com/BerriAI/litellm/pull/39531
- fix(team): generate team IDs for blank input by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39571
- fix(bedrock_mantle): stop dropping the web_search tool on /v1/responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35987
- chore: bump litellm-enterprise 0.1.63 -> 0.1.64, litellm-proxy-extras 0.4.92 -> 0.4.93 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39595
- fix(images): forward gpt-image supported params like background to OpenAI and Azure by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39525
- fix(proxy): return persisted team memberships from /user/new so first CLI login gets the default team by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39545
- fix(spend_tracking): add missing_session_id: omit to leave SpendLogs.session_id null without a client session by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39458
- fix: stop a cleared Organization field from failing key creation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39316
- fix(ui): show MCP servers and agents inherited from access groups on team overview by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39215
- fix(proxy): expose configured mode for auto-router models by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39619
- fix(ui): aggregate session token usage in the logs table by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39598
- fix(cost): apply off_peak_pricing in the dashscope cost calculator by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39592
- test(bedrock): drop EOL cohere.command-r-plus-v1:0 from local_testing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39608
- fix(openai): default stream usage on PrivateLink and regional api.openai.com hosts by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39614
- fix(proxy): drop anthropic-beta on the Vertex passthrough count-tokens route by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39597
- fix(headroom): resolve CCR retrieval on streaming /v1/responses by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38808
- fix(openai): bridge gpt-5.4+ tool calls to /v1/responses on every api.openai.com host by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39587
- fix(router): pin JWT-authenticated callers by user id in deployment_affinity by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39594
- fix(cost): bill bedrock_mantle web search at $12 per 1k queries using Bedrock's reported count by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39610
- fix(azure_ai): don't reclassify Foundry deployments as azure provider by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38975
- fix(vector_stores): only list vector stores the caller was granted by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39612
- feat(models): add gpt-6-astra pricing and metadata by @mateo-berri in https://github.com/BerriAI/litellm/pull/39622
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39593
- feat(router): limit heuristic_v2 auto-routers to one without the auto_router license feature by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39468
- fix(ui): clear agents when updating team permissions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39600
- fix(auto_router): bill the routing embedding to the caller's key and team by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39532
- test(router): cover get_configured_mode so router_code_coverage passes by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/39630
- fix: treat gpt-6 names as the gpt-5 request family in OpenAI and Azure configs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39631
- fix(prompts): key the in-memory prompt registry by environment by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38440
- fix(ui): let the Internal Users search box match user_id as well as email by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39604
- test(responses): bound the background stream cancel e2e so an upstream stall skips fast by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39617
- fix(vertex): add the API version to versionless project routes on the Vertex passthrough by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39625
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39648
- fix(spend_tracking): key /v1/messages spend rows on the msg_ id the client received by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39511
- ci(rust): build and test the ai-gateway server feature by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39493
- ci(ui): run the UI build check through the image's ui-builder stage by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39496
- fix(proxy): parse numeric multipart fields on /v1/images/edits back into numbers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39510
- fix(guardrails): remove the module-global translation mapping that leaked between tests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39543
- feat(azure_ai): add grok-4.6 to the model cost map by @mateo-berri in https://github.com/BerriAI/litellm/pull/39426
- fix: attach vector store search_results when a guardrail is registered by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38984
- fix(proxy): stop putting the literal string "None" in error payloads by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39521
- fix(router): keep retry breadcrumbs per request and out of the request snapshot by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39491
- fix(vector-stores): survive a failing vector store search in the chat completions hook by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39495
- fix(utils): redact credential kwargs from the set_verbose request line by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39526
- fix(bedrock): skip the SigV4 credential chain when a bearer token is configured by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39411
- fix(proxy-extras): kill the whole Prisma process group when a command times out by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39466
- fix(rag): forward the managed vector store's params to the search call by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39452
- fix(utils): redact credentials nested in extra_body on the verbose optional-params line by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39538
- fix(containers): pass upstream error status through and forward list pagination params by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39464
- fix(anthropic_messages): key bridged streaming spend rows on the streamed msg_ id by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39541
- fix(helm): render ingress-nginx compatible path types via ingress.controller by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39465
- fix(cache): use sync Redis batch reads by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39358
- fix(guardrails): rebuild the serving worker guardrail on PUT instead of patching it in place by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39243
- test(team-race): wait on pg_locks instead of a fixed sleep by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39611
- fix(agents): hide agents from non-admins who were never granted them by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39636
- fix(team_endpoints): stop partial /team/update from wiping team metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36328
- test(router): cover configured mode lookup by @moe-berri in https://github.com/BerriAI/litellm/pull/39634
- fix(responses): encrypt the response id on every streamed event by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39534
- fix(mcp): resolve OAuth broker endpoints by server_id with IP access checks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39432
- feat(proxy): enforce team isolation for provider-format batch ids and output files by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/33536
- fix(mcp): strip inbound auth scheme case-insensitively before token exchange by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39346
- fix(mcp): normalize a schemed authentication_token on the v2 and OpenAPI static paths by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39345
- fix(docker): match USE_DDTRACE case-insensitively and route build_from_pip through prod_entrypoint.sh by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39344
- perf(auth): skip object permission DB lookup when no vector stores requested by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39347
- fix(caching): don't trip redis circuit breaker on short timeout bursts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38999
- fix(access_groups): derive attached teams from the team table and reject unknown team ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39218
- test(router): drop duplicate get_configured_mode test failing ruff F811 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39659
- feat(cost): honor off_peak_pricing reasoning and cache-creation rates by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39635
- fix(openai): mint workload identity tokens for PrivateLink and regional api.openai.com hosts by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39652
- feat(ui): find rows by a pasted ID on keys, agents, memory, audit, and request logs by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39661
- test(proxy-extras): fake run_prisma instead of subprocess.run in the migrate deploy harness by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39669
- fix(scim): default-team fallback on create and keep memberships when PUT /Users has no groups by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39623
- fix(router): count tools and Anthropic system prompt in context-window pre-call check by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39663
- test(proxy-extras): repoint the migrate-deploy harness at the run_prisma seam by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/39673
- perf(spend): group /spend/logs summary by day in Postgres instead of per-row Prisma group_by by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39351
- fix(proxy): apply default_vertex_config location before building the Vertex passthrough base URL by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39662
- fix(anthropic_endpoints): return Anthropic type:error envelope for /v1/messages errors by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39037
- feat(ui): configure auto-router session affinity TTL by @tin-berri in https://github.com/BerriAI/litellm/pull/39679
- perf(mcp): cache SSO identity assertion reads on the ID-JAG path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39348
- test(e2e): match the Internal Users search placeholder shipped by #39604 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39678
- fix(ui): scroll admin table rows inside the table instead of the page by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39684
- fix(router): evict stale global pattern_router entries on upsert/delete by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39664
- fix(caching): keep a node timeout from forcing a cluster-wide topology reinit on redis-py 8.x by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39349
- fix(logging): blocked requests no longer report guardrail_status=success in multi-guardrail configs by @yucheng-berri
  in https://github.com/BerriAI/litellm/pull/39596
- fix(snowflake): normalize Cortex Claude request shapes by @tin-berri in https://github.com/BerriAI/litellm/pull/39453
- feat(proxy): per-worker admission control that rejects excess requests with 503 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39352
- fix(proxy): emit SSE keepalives on queue, rag, azure passthrough, usage chat and policy enrich streams by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39273
- fix(azure): restrict the storage credential chain to deployment identities by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39637
- fix(model_checks): drop wildcard routes like bedrock/* from /v1/models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/31731
- fix(mcp): pre-flight the ID-JAG credential at the transport edge by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35392
- feat(caching): add semantic_cache_scope to isolate semantic cache hits per end user by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39590
- feat(ui): add one-click Auto Router setup by @moe-berri in https://github.com/BerriAI/litellm/pull/39693
- fix(ci): pin setup-uv to v10.0.1 by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39111
- refactor(tests): restructure rust python harness around strategy definitions by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39628
- test(ocr): complete Rust unit test parity by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39689
- feat: page the public model hub table off /public/v1/model_hub, keeping every filter by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39691
- refactor(rust): extract config crate by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39706
- feat(python): rename Rust rollout API by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39704
- fix: restore Python compatibility and test 3.10 through 3.14 by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39399
- fix(spend-tracking): keep batch spend keys joinable after v1.99 provenance gate by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39568
- test: repair four chronically failing CI tests by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39770
- feat(team): report per-user spend within a team for JWT traffic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39771
- feat(router): add classifier circuit breaker by @moe-berri in https://github.com/BerriAI/litellm/pull/39701
- ci: report every failing test in a job instead of stopping at the first by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39772
- test(caching): drive the redis stall burst off the clock, not asyncio.wait_for by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39773
- fix(ui): clamp server-paginated DataTable page index when rowCount shrinks by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39776
- feat(mcp): use x-mcp-<access_group>-* headers as default upstream credentials for group members by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39717
- fix(ui): paginate per-user usage with the shared server-side DataTable footer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39682
- fix(proxy): log mid-stream /v1/messages failures as failures with partial usage by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39589
- fix(cost): honor off_peak_pricing in the fireworks_ai and perplexity cost calculators by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39632
- fix(organization): clear org budget limits when PATCH /organization/update sends null by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39670
- fix(organization): reject negative limits and unparseable budget_duration on PATCH /v2/organization by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/39793
- feat(organization): expose PATCH /v2/organization/{organization_id} in the OpenAPI schema by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39794
- fix(auto-router): route 1M complex tier to GPT Sol by @tin-berri in https://github.com/BerriAI/litellm/pull/39797
- fix(bedrock_mantle): anchor MANTLE_HOST_RE so custom Mantle hosts are honored by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39361
- fix(health): probe test_connection with the credential the request names by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39801
- fix(router): bound auto-router classifier latency by @moe-berri in https://github.com/BerriAI/litellm/pull/39696
- fix(ui): accept any routing group name the backend accepts by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39807
- fix(model_prices): verified registry audit, Databricks Sep-2026 catalog, realtime image pricing, deprecation dates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39388
- fix(jwt): invalidate JWT key mapping cache on /key/regenerate by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39808
- fix(complexity_router): fall back to a live peer when the decided tier model is fully cooled down by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39675
- feat(guardrails): roll up Bedrock guardrail cost per usage counter by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39196
- fix(auto_router): derive tier definitions in prompt editor by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39688
- fix(proxy): recognize opencode's bare x-session-id header for session affinity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39802
- feat(cli): sync OpenCode models from /v1/models in lite opencode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39789
- fix(spend-tracking): keep internal service-account key names readable in spend logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39572
- fix(anthropic): never carry cache_control on translated thinking blocks by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39815
- fix(responses/mcp): keep follow-up calls stateless when store=false by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36575
- fix(router): resolve retry_policy by exception hierarchy, add ServiceUnavailableErrorRetries and DefaultRetries by
  @shivamrawat1 in https://github.com/BerriAI/litellm/pull/35853
- fix(headroom): bound the /v1/compress and /v1/retrieve calls with a timeout by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39527
- feat(vector_stores): add a MongoDB vector store provider for Atlas and self-managed deployments by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39811
- fix(fireworks_ai): resolve tool_choice and reasoning support for short model names by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39763
- fix(datadog_llm_obs): keep the guardrail audit record under message redaction by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39702
- fix(proxy): invalidate end-user spend counter and cache on budget reset (#39726) by @amasen02 in
  https://github.com/BerriAI/litellm/pull/39729
- fix(proxy): strip every TypedDict qualifier before numeric form-field detection by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39780
- fix(bedrock): stop sending toolConfig tool definitions to guardrails on passthrough converse by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39281
- feat(shadow_eval): judge tool-call turns instead of dropping or erroring on them by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39818
- feat(router): auto-escalate stalled complexity-router tasks by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39809
- fix(team_endpoints): let member_delete clear a team left on the user row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38703
- feat(cost-map): add azure/gpt-6-astra and azure/us/gpt-6-astra Foundry pricing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39827
- feat(complexity_router): let the LLM classifier see request images by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39825
- feat(access-groups): resolve resource names on access group responses by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39822
- fix(datadog_llm_obs): keep guardrail_cost_by_unit on redacted spans by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39848
- test(store_model_in_db): assert the 400 contract in the unknown-model spend log test by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39842
- feat(cli): add `lite debug claude` session report and /debug-lite slash command by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39435
- test: deflake JWT tamper, fuzzy picker, tag routing, liveliness, redis stall burst, and pre-commit interrupt tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39306
- feat(otel): stamp litellm.request.route on the LLM call span by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39698
- feat(shadow_eval): scope a job to model groups, ANDed with its key, team, and user targets by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39828
- test(e2e/batches): assert Bedrock batch cancel and list in the lifecycle by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39847
- refactor: clear fresh tech debt from the last 24 hours (2026-09-03, 2026-09-04) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39518
- refactor(typing): cut 1,397 Any errors across 183 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39461
- fix(responses): decode JSON-string tool schemas before sending to the provider by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39844
- feat(helm): render nodeSelector, tolerations, and affinity on the componentized chart migrations Job by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/39843
- fix(mcp): let config.yaml MCP servers pin server_id by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39286
- feat(dashboard): configure classifier vision input by @tin-berri in https://github.com/BerriAI/litellm/pull/39840
- fix(batches): register ownership for every batch create path by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39810
- fix(proxy): gate the OpenAI websocket passthrough behind an explicit opt-in by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39841
- fix(ui): bring the inline-object lint budget back under its ceiling by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39856
- fix(realtime): relay the upstream websocket close to the client instead of hanging by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39851
- feat(router): meter auto-router tier and prompt customization against the auto_router license feature by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39674
- fix(shadow_eval): size the judge output cap for a judge that reasons by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39817
- feat(organization): expose PATCH /v2/organization/{organization_id} in the OpenAPI spec by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39672
- fix(ui): make Admin UI table pagination honor the selected page size by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39680
- chore: bump litellm-enterprise 0.1.64 -> 0.1.65, litellm-proxy-extras 0.4.93 -> 0.4.94 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39912
- test(e2e): repair the wildcard readiness probe and the semantic auto-router spend assertion by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39804
- fix(guardrails): record guardrail information for undecorated custom apply_guardrail overrides by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39727
- feat(responses): honor supported_endpoints /v1/responses opt-in for OpenAI-compatible deployments by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39725
- fix(router): hold max_parallel_requests slot until streaming response is exhausted or closed by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39859
- fix(proxy): retry deadlocks and requeue spend logs on any DB write error by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39883
- fix(mcp): reject URL credentials for none auth by @tin-berri in https://github.com/BerriAI/litellm/pull/39926
- fix(hide-secrets): stop redacting benign identifiers by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39879
- perf(logging): scan large base64 payloads for log truncation off the event loop by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39890
- fix(proxy): make the invalid-model 403 path cheap under a burst of rejections by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39892
- test(e2e): cover Anthropic /chat/completions streaming and tool calls by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39916
- fix(router): coordinate async and sync failure handlers at remaining router call sites by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39887
- fix(cloudzero): infer daily batch schema from every row by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39871
- fix(cloudzero): preserve late resource tags by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39873
- feat(ui): deep link guardrail detail with ?guardrail= on guardrails pages by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39930
- test: repair two CI tests broken by intentional changes by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39932
- feat(terraform/gcp): dependencies-only mode and bring-your-own-network for GKE by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39695
- test(e2e): cover Anthropic and OpenAI prompt caching, Cohere embeddings, and costed /openai chat passthrough by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/39920
- test(e2e): cover key spend reset, regenerate grace period, and the llm_api_routes grant by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39917
- test(e2e/ui): select 50 rows per page before asserting the Tags and Model Hub tables overflow by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39934
- feat(auto-router): decouple compression between the routing decision and the model call by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39823
- feat(mcp): renew the stored SSO identity assertion behind ID-JAG by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35401
- feat(mcp): warn when an oauth2_id_jag server outruns the SSO provider's assertion capture by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35394
- perf: lazy-load SDK symbols so import litellm stays under 60 MB RSS by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39121
- test(e2e): cover presidio post_call, tool_permission, and weave logging cells by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39279
- fix(ci): grant pull_requests write for release wheel reporter by @cursor[bot] in
  https://github.com/BerriAI/litellm/pull/39922
- feat(guardrails): add non-blocking flag() verdict to custom code guardrails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39728
- feat(proxy): serve Prometheus /metrics from a separate process via --prometheus_metrics_port by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39889
- fix(mcp): scan and mask MCP tool call arguments in unified guardrails by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35142
- fix(proxy): reject ambiguous name or alias keys in mcp_tool_permissions on write by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39947
- test(e2e): stream a longer /v1/messages reply so the delta-count pin has margin by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39946
- feat(ui): show guardrail usage units and cost on the Guardrails Monitor by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39853
- fix(ui): show indirectly granted and name-keyed MCP servers in the tool matrix by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35154
- test(e2e): prove Vertex context caching on the first cold call and on the spend row by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39938
- feat(ocr): add Cohere Parse support for cohere and azure_ai by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39862
- fix(proxy): keep guardrail cost in spend on cache hits by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39960
- test(e2e): judge /v1/messages streaming on the clock, not on the provider's delta count by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39953
- fix(ui): remove unreachable AI Hub dialog that put the session key in a URL by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39968
- fix(ui): read Usage Total Requests tile from gateway request counts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39963
- revert: perf: lazy-load SDK symbols so import litellm stays under 60 MB RSS (#39121) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39969
- chore: rebuild Admin UI bundle for the next release by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39959
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39849
- fix(proxy): redact provider keys from pass-through failure tracebacks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39964
- fix(file_search): scope emulated file_search to the request's vector stores by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39972
- feat(cli): add lite pi to run the pi coding agent through the proxy by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/36841
- feat(pricing): add GovCloud pricing for every live but unpriced Bedrock model by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39764

**Full Changelog**: https://github.com/BerriAI/litellm/releases/tag/v1.108.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). This release is signed
with the key introduced in
[commit `e82a3c6`](https://github.com/BerriAI/litellm/commit/e82a3c646908ba0a6ee0beddc4310d7a6cac4065).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the published signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.6
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.106.6/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.6
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(proxy): backport #46712 gzip scoping and off-loop compression to stable/1.106.x for v1.106.6 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/48680

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.106.5...v1.106.6

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.5
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.106.5

1 PR. 1 changed. No action needed to upgrade

### Changes

- **Logging and observability:** Changed failure logs for rejected requests to keep only core request fields, `tags` and
  guardrail details (#48599) <sup>Also in [1.103.10](https://github.com/BerriAI/litellm/releases/tag/v1.103.10),
  [1.104.8](https://github.com/BerriAI/litellm/releases/tag/v1.104.8),
  [1.105.6](https://github.com/BerriAI/litellm/releases/tag/v1.105.6)</sup>
- **Logging and observability:** Changed the GCS logger to use the bucket and credentials configured on the proxy
  (#48599) <sup>Also in [1.103.10](https://github.com/BerriAI/litellm/releases/tag/v1.103.10),
  [1.104.8](https://github.com/BerriAI/litellm/releases/tag/v1.104.8),
  [1.105.6](https://github.com/BerriAI/litellm/releases/tag/v1.105.6)</sup>

---

Backport #48605 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.106.4...v1.106.5)

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.4
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.106.4

3 PRs. 2 fixed. No action needed to upgrade

### Changes

- **Deployment:** Fixed the proxy sometimes exiting on startup with an `ImportError` when it cannot reach the remote
  model cost map, broken since v1.104.0 (#46711) <sup>Also in
  [1.104.7](https://github.com/BerriAI/litellm/releases/tag/v1.104.7),
  [1.105.5](https://github.com/BerriAI/litellm/releases/tag/v1.105.5)</sup>
- **Deployment:** Fixed image scans flagging brotli 1.2.0, the emSign ECC Root CA - G3 and unused lockfile packages
  (#48283, #48300)

---

Backport #48294 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.106.3...v1.106.4)

> [!IMPORTANT] **The image-signing key has changed.** Starting with this release, every Docker image and Helm chart is
> signed with the new cosign key from commit
> [`e82a3c6`](https://github.com/BerriAI/litellm/commit/e82a3c646908ba0a6ee0beddc4310d7a6cac4065). Verifying with the
> previous key from commit `0112e53` will fail.
>
> Update anything that pins the old `cosign.pub`: `cosign verify` scripts, CI checks, and admission policies such as
> Kyverno, Sigstore policy-controller or Connaisseur.
>
> New `cosign.pub` SHA-256: `e3fe3e08c44b16407fe0b37c43b4f8b603b3a0f4ee74c29e647bc022d762c2c0`

## Verify this release

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/e82a3c646908ba0a6ee0beddc4310d7a6cac4065/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.3
```

Same command for `litellm-database`, `litellm-non_root` and the `docker.io/litellm/*` images

## What's new in 1.106.3

4 PRs. 1 changed, 1 removed. 1 needs action

### Action required

- **Deployment:** Verify image signatures with the `cosign.pub` from commit `e82a3c6`, the previous key no longer
  matches (#48103) <sup>Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8),
  [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6),
  [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)</sup>

### Changes

- **Deployment:** Removed the eMudhra root CA from every certificate bundle the SDK, proxy and Docker images trust
  (#47670, #47969, #48139) <sup>Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8),
  [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6),
  [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)</sup>
- **Deployment:** Changed the cosign key that signs Docker images and Helm charts to the one from commit `e82a3c6`
  (#48103) <sup>Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8),
  [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6),
  [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)</sup>

---

Backport #48078 · Backport #48142 · [Full changelog](https://github.com/BerriAI/litellm/compare/v1.106.2...v1.106.3)

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.2
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.106.2/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.2
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(count_tokens): backport Bedrock Mantle 404 fallback to stable/1.106.x by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/47742
- fix(batches)!: backport P0 batch-cost, pricing and translation fixes to stable/1.106.x for v1.106.2 by @mrinal-berri
  in https://github.com/BerriAI/litellm/pull/47736
- fix(proxy): backport LIT-145 spend and cost fixes to stable/1.106.x for v1.106.2 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/47695

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.106.1...v1.106.2

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.106.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.106.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- test(mcp): fire MCP client test deadlines on conditions instead of wall-clock time by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44166
- fix(cost-map): add OpenAI TTS and GPT-5.x deprecation dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44175
- fix(tracing): unify ClickHouse storage configuration by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/43941
- feat(docker): one-command quickstart that starts the gateway, Postgres, and the admin UI by @misbahsy in
  https://github.com/BerriAI/litellm/pull/43673
- fix(lens): simplify the example investigation preview by @moe-berri in https://github.com/BerriAI/litellm/pull/44123
- chore(helm): drop migrationJob values the chart never reads by @Bernedotcom2312 in
  https://github.com/BerriAI/litellm/pull/42141
- fix(ui): register tencent in the Add Model provider dropdown by @jimaldon in
  https://github.com/BerriAI/litellm/pull/40924
- test: remove 130 legacy tests owned by stronger unit proofs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44157
- feat(mcp)!: disable stdio MCP servers by default by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44066
- fix(proxy): exit when DATABASE_URL is set but the Prisma toolchain is missing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44207
- fix(proxy): preserve lifespan state across all entrypoints by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44214
- fix(oci): resolve the GenAI endpoint realm from the compartment OCID instead of hardcoding oraclecloud.com by
  @fede-kamel in https://github.com/BerriAI/litellm/pull/43180
- fix(chatgpt): preserve requested service tier in Responses calls by @SteffanWolter in
  https://github.com/BerriAI/litellm/pull/40108
- fix(ui): leave unset callback select params out of the save payload by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44213
- fix(proxy-extras): hand libpq a root cert, not Prisma's sslcert, when the migration job builds indexes by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44203
- feat: add Laya gateway and OSS classifier providers by @tin-berri in https://github.com/BerriAI/litellm/pull/43626
- fix(auto-router): count usage savings by selected UTC request day by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44115
- fix(lens): preserve framework agent names and GenAI message content by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44218
- feat(jwt): auto_register_map_existing_key maps JWT to the user's existing virtual key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42375
- feat(ui): select Laya for OSS classification by @tin-berri in https://github.com/BerriAI/litellm/pull/43768
- fix(otel): tolerate non-dict callback_settings.otel and ignore bare EXCLUDED_SERVICES env by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44086
- fix(proxy): carry key, team and project tags into pass-through spend logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42662
- feat(ui): add System One (Jev) tab to the playground by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44043
- chore: bump litellm-proxy-extras 0.4.104 -> 0.4.105 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44234
- chore(prices): add xAI grok-voice-transcribe-1.0 deprecation date by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44237
- fix(exa): fall back to highlights/summary when text is missing by @wakqasahmed in
  https://github.com/BerriAI/litellm/pull/42213
- fix(scim): apply path-less group PATCH ops instead of storing them under an empty metadata key by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43978
- fix(lens): run investigations with configured wildcard models by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44233
- fix(ui): shrink the sidebar logo so it stops outweighing page titles by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44247
- feat(tracing): support claude agent sdk traces with agent name, logo and chat content by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44248
- fix(ui): make model leaderboard chart bars wide and readable by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44249
- test: repair stale and polluting tests red on scheduled main CI by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44229
- feat(traces): type queries and align read access with log visibility by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/44228
- chore(ui): untrack tsconfig.tsbuildinfo and gitignore *.tsbuildinfo by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44261
- refactor(mcp): extract upstream preparation and support modern clients by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/44232
- fix(lens): default to traces and reopen span details by @moe-berri in https://github.com/BerriAI/litellm/pull/44260
- fix(bedrock): surface unrecognized converse-stream event frames instead of an empty turn by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44112
- perf(proxy): batch daily model usage writes instead of upserting per request by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44243
- test(integration): opt the config pass-through spend-log case into auth by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44265
- test: fix three order-dependent and timing-flaky tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44271
- fix(ui): make the Lens traces refresh button always clickable by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44252
- feat(lens): add sample previews and improve setup and worker feedback by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44268
- chore(openrouter): sync prices, limits and deprecation dates from the models API by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44287
- refactor(traces): type the ClickHouse query help response by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44285
- fix(proxy): stop queued registry read-throughs spending the resync budget by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44277
- feat(lens): show investigation progress as one staged bar with time left by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44301
- refactor(ui): compose dashboard pages with shared layouts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44306
- fix(proxy): share ownership permissions for spend logs and traces by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/44239
- fix(proxy-extras): retry P3009 when a peer already recovered the named migration row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44283
- fix(bedrock): price amazon nova 2 pro preview at the standard tier by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44302
- feat: add Bespoke Nimble gateway and OSS classifier support by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44246
- fix(anthropic): stop repeating streamed thinking text in the signature chunk by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44127
- fix(responses): drop bridge-minted reasoning items from OpenAI replays by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44132
- feat(bedrock): drop lookaround regex patterns from tool schemas for Converse models that reject them by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44138
- feat(bedrock): serve gpt-5.6+ chat completions natively by default, with chat_completions/ opt-in for gpt-oss and grok
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44307
- feat(lens): issue briefs with problem, user goal, outcome and test cases by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44311
- fix(responses): keep gpt-5.4/5.5 tool calls on chat and merge bridged tool calls into one choice by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44295
- fix(cost): price rule-only model names at the deployment's rate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44144
- fix(auto-router): attribute router-day savings without spend logs or a session by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44226
- test(integration): let run.py select cells by pytest node id by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44319
- fix(bedrock): honor unsupported reasoning effort levels for OpenAI GPT models by @Aasif-Multani in
  https://github.com/BerriAI/litellm/pull/44183
- feat(lens): add preset watch-for checks to investigation setup by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44313
- fix(proxy): use OpenAI workload identity federation tokens on /openai_passthrough by @6matt in
  https://github.com/BerriAI/litellm/pull/44140
- feat(interactions): durable cross-pod settlement for background interaction billing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41955
- fix(streaming): keep the finish_reason of the provider's last content chunk in the logged response by @joeym82956 in
  https://github.com/BerriAI/litellm/pull/44318
- fix(bedrock): send the anthropic-workspace-id header to Bedrock Mantle by @kohjunhao in
  https://github.com/BerriAI/litellm/pull/44173
- fix(guardrails): run unified guardrails on /v1/images/edits by @michelligabriele in
  https://github.com/BerriAI/litellm/pull/44195
- feat(scaleway): add rerank support by @ankit373 in https://github.com/BerriAI/litellm/pull/44160
- fix(vector_stores): return managed file ids from vector store file list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43800
- fix(proxy): return 4xx instead of 500 for missing required params, invalid pagination and unknown ids by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43787
- fix(guardrails): encrypt guardrail litellm_params secrets at rest by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43627
- fix(search_tools): encrypt search tool litellm_params at rest by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43631
- feat(roi): add GitLab sources and branch cost attribution by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44324
- fix(model-prices): mark azure us/eu responses-only models as mode responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44323
- revert(cost): revert "fix(cost): price rule-only model names at the deployment's rate" (#44144) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44335
- fix(proxy): stamp the client alias on a copy of each streamed chunk so pricing sees the deployment model by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44341
- revert(responses): revert "fix(responses): keep gpt-5.4/5.5 tool calls on chat and merge bridged tool calls into one
  choice" (#44295) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44344
- refactor(dashboard): migrate to zod 4 and openai 6 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44345
- feat(ui): move LiteAdmin into the header with a docked side panel by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44293
- fix(responses): merge bridged tool calls into the same choice as the text by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44346
- feat(ui): improve trace inspection and ROI estimation by @moe-berri in https://github.com/BerriAI/litellm/pull/44351
- refactor(ui): reorganize Lens dashboard components by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44354
- refactor(ui): inject Lens backends as services instead of a fake HTTP client by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44369
- refactor: clean up fresh tech debt from 2026-10-02 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44362
- feat(traces): tracing development seed by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44363
- refactor(types): replace Any with proven types in 4 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44370
- build(deps): suppress unfixed braces GHSA-vfj7-8cjw-p6xm to clear osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44347
- fix(azure): add MAI-Image max_input_tokens from models sold directly page by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/44375
- fix(proxy): emit postgres service spans only on real DB reads in auth cache helpers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44148
- fix(otel): nest cache spans under their operation and name service spans by purpose by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44150
- fix(otel): name postgres service spans by operation and table by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44240
- perf(proxy): stop prompt-cache eligibility from tokenizing the whole conversation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44221
- fix(proxy): keep the database error when the log_db_metrics failure hook raises by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44383
- feat(azure): add azure_ai/kimi-k2-thinking from Azure Kimi pricing page by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44382
- feat(harness): add Harness.TOOL_LOOP, a minimal in-process tool-calling loop by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44391
- feat(decisions): add unified /v1/decisions endpoint for Jev-compatible providers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44236
- fix(lens): paginate trace reads within ClickHouse limits by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44384
- feat(lens): live dot field timeline and full-screen traces view by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44390
- feat(ui): make LiteAdmin enterprise-only by @tin-berri in https://github.com/BerriAI/litellm/pull/44399
- fix(bedrock): stop emitting Converse cachePoint blocks for Kimi K3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44292
- test(cost): pin OpenAI reported web search count with mixed actions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44414
- fix(ci): give the pass-through auth regression test a real FastAPI app by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44403
- fix(azure): add azure_ai/flux.2-pro input token limit from the models sold directly page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44405
- fix(lens): batch run reads and reset trace pagination by @moe-berri in https://github.com/BerriAI/litellm/pull/44398
- fix(lens): preserve full trace access and expose investigation failures by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44406
- feat: add make lens-dev for one-command lens local dev by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44413
- fix(bedrock): honor the per-request timeout on Converse and Invoke streaming (internal copy of #38210) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44134
- feat(traces): render curated SQL examples from shared files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44388
- fix(model_prices): registry audit 2026-10-03, add cohere embed v5, grok-imagine-video-1.5-lite and openrouter
  gpt-image rows by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44376
- refactor(traces): extract snapshot cache by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44424
- feat(lens): always-on investigations with findings and investigations tables by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44418
- feat(docker): add a Windows quickstart in PowerShell, and a styled terminal for both quickstarts by @misbahsy in
  https://github.com/BerriAI/litellm/pull/44310
- feat(proxy): serve a Codex-native model catalog with per-model service_tiers from /v1/models by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44136
- refactor(types): replace Any with proven types in 9 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44389
- fix(proxy): treat Postgres connection exhaustion as DB unavailable, not poison spend-log rows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44270
- fix(proxy): treat Postgres connection exhaustion as backpressure, not poison rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44266
- fix(lens): release budget reservations when the analysis model call fails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44431
- fix(mcp): preserve upstream tool schemas and parameter headers by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/44425
- fix(bedrock_mantle): route Claude chat completions to the native Messages endpoint by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43646
- fix(tracing): preserve spend identity and gateway correlation by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/44421
- feat(roi): measure shipping velocity, quality, and recorded spend by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44426
- fix(azure): set text-embedding max input to 8192 from the models sold directly page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44449
- feat(ui): show invitation and reset password links in a copyable field by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44454
- feat(lens): coordinate worker releases and bundled installs by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44428
- fix(auth): resolve hidden model_group_alias entries in the zero-cost budget check by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43741
- fix(vertex_ai): forward system and tools to partner model count_tokens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43900
- fix(traces): reject conflicting spend aliases and unrelated HTTP siblings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44456
- chore(cost-map): add azure_ai/kimi-k2-thinking retirement date from the Azure retired models page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44455
- fix(health): probe Bedrock Mantle Claude deployments over the Anthropic Messages API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44419
- fix(tests): match the OS bind error in the owned-proxy port-race retry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44462
- feat(anthropic): workload identity federation and pluggable identity sources by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44448
- test(integration): exact four-part translation cases on a shared fake provider and shared YAML deployment by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44451
- feat(roi): default people and branch lists to matched accounts by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44465
- feat(enterprise): bundle LiteAdmin Slack with native gateway login by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44444
- fix(caching): count tool_call cache_control marks in the injection census by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43556
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44466
- fix(lens): preserve approved worker digests and harden its image by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44467
- feat: improve Lens dev seeding and live UI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44468
- test(ui): wait for step search value to settle in TraceDrawer test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44470
- feat(ui): share trace drawer as a closable SidePanel and polish Lens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44473
- fix(lens): align source setup with available worker images by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44476
- feat(sdk): add run_tool_loop and arun_tool_loop helpers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44381
- feat(lens): guide setup through the first investigation by @moe-berri in https://github.com/BerriAI/litellm/pull/44475
- test(ci): fix six CircleCI test regressions on main by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44429
- fix(proxy-extras): log v1 migration failures at ERROR so LITELLM_LOG=ERROR shows them by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44202
- feat(ui): inline Lens settings tab and investigation editor by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44479
- feat(mcp): hand listed-tool description and input schema to pre-call hooks per caller by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41162
- refactor: clean up fresh tech debt from 2026-10-03 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44484
- fix(otel): read the registered v2 logger without importing the proxy by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44485
- test(mcp): keep the SSO assertion round trip from matching its refresh token inside random ciphertext by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44494
- test(ci): pin the ROI estimator flag and the prompt-cache counter in two drifted tests by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44499
- refactor(ui): move TraceView into components/lens/traces by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44501
- refactor(ui): rename view_logs to logs and split request, audit and detail by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44505
- refactor(ui): share CopyButton between Lens traces and logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44513
- refactor(lens): storage-independent trace reads, shared keyset pager, typed read failures by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44422
- fix(ci): send the Lens preview body as selection in the tracing endpoint tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44525
- fix(azure): set gpt-realtime-2.1 retirement dates from the retirement schedule by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44526
- fix(ci): repair the security sweep and Lens billing integration tests for ROI, JWKS, and release identity changes by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44529
- fix(dashboard): route dev API calls on Accept and fail fast on non-JSON 2xx by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44528
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44533
- refactor(ui): route dashboard URL state through nuqs parsers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44537
- fix(logging): deduplicate streaming failure callbacks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44442
- feat(proxy): add LITELLM_FIPS_MODE startup gate with provider assertion and loud password migration failure by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42700
- fix(guardrails): run the end-of-stream post_call scan when the client disconnects mid-stream by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43839
- refactor(mcp): fix Sequence/list return mismatch and collapse record_listed_tools wrapper by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44556
- chore(cost-map): add azure retirement dates for gpt-4o-realtime-preview-2024-10-01 and jamba-instruct by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44567
- feat(ui): add persistent columns and loading skeletons to Lens runs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44579
- fix(ui): remove Top models by task card from Model Leaderboard by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44502
- refactor(rust): track ClickHouse migrations in a checksummed ledger by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44580
- refactor(ui): extract shared timeline and time-range controls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44584
- fix(azure): set gpt-4o-transcribe retirement date from the retirement schedule by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44585
- ci: move Postgres, MCP and Redis suites to CircleCI integration by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44453
- chore!: retire the integrated ROI calculator by @moe-berri in https://github.com/BerriAI/litellm/pull/44477
- fix(caching): key response cache by router model group in litellm_metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44542
- fix(auto-router): align preview and serving default resolution by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44436
- fix(mcp): bind OAuth clients to their upstream issuer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37777
- feat(guardrails): add llm shield pii redaction and rehydration guardrail by @ninadphalak in
  https://github.com/BerriAI/litellm/pull/42645
- refactor(tracing): generate existing HTTP request models from Rust schemas by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44591
- ci: run unit selections from GHA test-path and drop the CircleCI unit jobs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44461
- fix(ui): make mobile sidebar and top bar responsive by @moe-berri in https://github.com/BerriAI/litellm/pull/44603
- refactor(types): replace Any with proven types in 137 files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/44478
- fix(ui): restore inline Lens onboarding and responsive layout by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44604
- test(integration): anthropic-route basic translation cases for six Claude models on messages, chat completions and
  responses by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44607
- fix(responses): report truncated bridged output as incomplete and echo request params by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44460
- fix(proxy): enforce internal-user model creation prohibition by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44438
- chore(harness): drop the unused Any import left in harness options by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44625
- fix(harness): drop the unused Any import that fails ruff on main by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44627
- refactor(proxy): rename management/teams/access.py to authz.py by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44624
- feat(tracing)!: return only data from SQL queries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44609
- fix(openai/realtime): drop model from upstream URL for intent=transcription by @michelligabriele in
  https://github.com/BerriAI/litellm/pull/43854
- fix(gemini): add priority tier audio input price to three Gemini rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44632
- fix(cost): bill per-second transcription models outside chat modes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44458
- fix(ui): explain why team member reset spend is unavailable instead of hiding it by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44629
- test(integration): bedrock_converse-route basic translation cases for six Claude models on messages, chat completions
  and responses by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44646
- test(integration): run the anthropic /v1/responses basic translation cases now that the bridge echoes request params
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44615
- feat(lens): restore compact navigation with live investigation review by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44472
- feat(proxy): limit which models an end user can call by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43904
- fix(sso): let CLI and Claude Code gateway sign-in through on DISABLE_ADMIN_UI nodes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44620
- feat(ui): declare shared search operators and flush queries on blur by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44665
- fix(lens): make tool steps and conversations readable by @moe-berri in https://github.com/BerriAI/litellm/pull/44645
- fix(ui): send null instead of $0 when a team's member default budget is cleared by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44644
- test(integration): azure_ai-route basic translation cases for six Claude models on messages, chat completions and
  responses by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44658
- test(integration): basic translation cases for the openai_responses route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44663
- feat(lens): analyze trace workspaces with confined Python and compaction by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44640
- fix(vertex-ai): add deprecation_date to gemini-3.1-flash-lite-image by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44639
- fix(bedrock): add priority and flex prices for Grok 4.3, 4.6, 4.7 and Kimi K3 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44670
- test(integration): pin the Claude-tokenizer recount for streamed claude-sonnet-5 no-usage cases by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44643
- feat(proxy): embed enterprise LiteAdmin MCP in LiteLLM images by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44610
- test(integration): basic translation cases for the azure route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44672
- test(integration): assert the Messages API health probe on Mantle Claude by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44612
- refactor(rust): rename litellm-framing crate to litellm-framer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44683
- test(integration): basic translation cases for the gemini route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44662
- test(integration): basic translation cases for the openai route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44667
- refactor(rust): derive string enum serde through strum and serde_with by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44675
- fix(spend-tracking): stop caching failed spend-log metadata lookups as confirmed misses by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43560
- fix(proxy): let a listed team alias win over a same-named key alias in the customer model check by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44677
- chore: move PR template to PULL_REQUEST_TEMPLATE/general.md, add rust.md by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44693
- fix(router): retry a /v1/messages stream the provider drops before the first content chunk by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44276
- fix(lens): persist final coverage with source diagnostics by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44682
- test(integration): point the scratch upgraded proxy's read replica at the scratch database by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44613
- fix(lens): show investigation findings for agent traces by @moe-berri in https://github.com/BerriAI/litellm/pull/44696
- fix(build): rebuild the Rust bridge when uv sync sees Rust sources change by @nate-berri in
  https://github.com/BerriAI/litellm/pull/44708
- fix(lens): preserve span timestamps in investigation evidence by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44702
- ci: split slow unit shards and build the Rust bridge once per run by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44622
- test(rust_bridge): expect PartRow start_time and end_time as required LENS_CONTENT fields by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44719
- chore(deps): bump langgraph-sdk from 0.4.2 to 0.4.4 by @dependabot[bot] in
  https://github.com/BerriAI/litellm/pull/44713
- feat: add Reka as an OpenAI-compatible provider by @anniejeng in https://github.com/BerriAI/litellm/pull/44278
- feat(ui): support native decisions endpoint in decision playground by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44664
- fix(lens): reconstruct native coding agent conversations by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44711
- fix(responses): honor request cache controls on chat completions bridged to the Responses API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44676
- fix(deps): bump source-map-js, smol-toml, mako, multidict and werkzeug for OSV advisories by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44728
- test(integration): rename translation runner run to assert_translation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44741
- feat(lens): show investigation names in findings table by @moe-berri in https://github.com/BerriAI/litellm/pull/44753
- feat(ui): configure cache-aware auto routing by @tin-berri in https://github.com/BerriAI/litellm/pull/43396
- fix(lens): bound result recovery and preserve partial results by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44692
- feat(prometheus): cap series per metric for every labeled metric by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44420
- feat(lens): type to filter the traces agent dropdown by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44745
- test(lens): use current worker protocol in billing integration by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44760
- feat(model_prices): add chatgpt subscription rows for the gpt-6 family by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44758
- test(e2e): assert the sibling-replica cooldown through the router by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44706
- test(integration): basic translation cases for the bedrock_invoke route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44752
- fix(gemini): stop replaying thinking block signatures to Gemini by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44661
- fix(ci): namespace claude session ids in tracing seeds and allowlist /v1/logs on backend by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44761
- fix(proxy): judge the free-model budget waiver by the group an alias routes to by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44638
- test(integration): basic translation cases for the vertex_ai route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44751
- fix(vertex_ai): apply regional endpoint uplift on image generation cost path by @nate-berri in
  https://github.com/BerriAI/litellm/pull/44679
- refactor(tests): extract Rust cache test split from #44714 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44780
- feat(proxy): cap batch file records, daily batch uploads, and per-file downloads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43632
- feat(lens): add copy link button to trace header by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44749
- test(integration): keep scripted upstream connections open past the proxy's keepalive by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44695
- test(integration): basic translation cases for the bedrock_mantle route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44750
- fix(chatgpt,github_copilot): refuse device-code login inside an event loop or worker thread by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39585
- feat(bedrock): add glm 5.3 cross-region rows and nova 2.5 sonic by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44710
- fix(responses): honor caller stream flag when provider forces SSE (internal copy of #34095) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41235
- refactor(cache): remove dead Cache._native_cache runtime path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44785
- fix(vertex_ai): add regional endpoint uplift to gemini-3.1-flash-image by @nate-berri in
  https://github.com/BerriAI/litellm/pull/44673
- feat(ui): lead the Lens investigation detail with a run report by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44786
- fix(ui): polish Lens runs loading, reload, and time range menu by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44789
- refactor(types): move SpanAttributes, SpecialHeaders and AllowedModelRegion out of proxy._types by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44717
- refactor(types): import proxy-only types under TYPE_CHECKING in SDK modules by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44740
- refactor(logging): load enterprise alerting loggers lazily so import litellm skips proxy types by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44762
- perf(types): defer pydantic schema builds via shared LiteLLMBaseModel by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44720
- fix(router): price a model group from the deployments that serve it by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44732
- refactor: remove fresh tech debt from the 2026-10-05 window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44821
- fix(azure): add gpt-6-sol priority processing prices by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44829
- refactor(types): replace Any with proven types in 6 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44491
- test: deflake the JEV classifier select and two router tests that inherited leaked state by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44840
- refactor(rust): rename litellm-core to litellm-inference by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44802
- refactor(rust): extract inference-transcription crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44809
- refactor(rust): extract inference-responses crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44811
- refactor(rust): extract inference-messages crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44818
- refactor(rust): extract inference-chat crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44827
- refactor(rust): extract inference-ocr crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44832
- chore(rust): prune inference deps and rewrite layering docs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44836
- fix(otel): name an Arize project on every OTel v2 Arize export by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44605
- fix(otel): gate the Arize OTel v2 exporter on operator credentials by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44596
- fix(otel): honor per-team Arize sampling rates in OTel v2 fan-out by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44595
- fix(model_prices): gemini deep research input limits, vertex flash retirement dates, azure data zone gpt-6.1-sol
  pricing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44633
- refactor(types): replace Any with proven types in 157 files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/44798
- fix(sap): correctly handle cache_control by @yamaceay in https://github.com/BerriAI/litellm/pull/39122
- fix(responses): stop SDK retries nesting under router retries, and unbreak CircleCI integration tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44791
- fix(cost-map): update together_ai Kimi-K3 and Qwen3.8-Flash prices to published rates by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44864
- fix(ui): restore key activity search to the top of the tab and add model activity search by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44521
- refactor(rust): extract inference-testing crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44873
- fix(ui): read MCP submission rules from bare-array /config/list response by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44648
- chore(model_prices): remove malformed, duplicate and decommissioned palm cost map entries by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44880
- fix(azure): add model router flat fee to azure provider cost tracking by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44876
- chore(pricing): add azure model-router and whisper rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44872
- fix(security): remove the publicly known master key from the repo by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44718
- chore(prices): add gemini/gemini-nano-banana-2.1 from the Gemini pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44868
- fix(ci): skip the generated dashboard bundle in the master key guard by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44890
- fix(model_prices): correct supported_endpoints on gemini and vertex image rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44891
- feat(vertex-ai): add gemini-nano-banana-2.1 and Nano Banana 2 priority pricing by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44892
- fix(lens): reuse trace reviews and consolidate findings across runs by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44778
- fix(lens): paginate visible conversation entries by @moe-berri in https://github.com/BerriAI/litellm/pull/44878
- refactor(rust_bridge): remove rule-gated native secret-manager selection by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44906
- feat(otel): let team and key Arize callbacks choose the OTLP transport by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44492
- feat(proxy): add opt-in vector_store_deny_by_default for least-privilege vector store access by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44244
- feat(auth): deny search tools by default when search_tool_deny_by_default is set by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44490
- fix(lens): correlate native gateway spend with exact call evidence by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44738
- fix(caching): never store or serve a chat completion with no choices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44709
- fix(auto-router): separate tuning and select chained heuristic by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44928
- fix(lens): copy supported trace and span content requests by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44902
- fix(tracing): retain native logs and headless tool results by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44894
- fix(lens): preserve chronological order when grouping trace steps by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44895
- fix(tracing): preserve optional provider evidence in fixture replay by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44930
- fix(lens): use async-timeout on python 3.10 for budget reservation timeouts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44911
- perf(lens): reduce rendering on live investigations by @moe-berri in https://github.com/BerriAI/litellm/pull/44935
- fix(logging): log spend once for large non-streaming requests on the chat to Responses bridge by @hektorjg in
  https://github.com/BerriAI/litellm/pull/44508
- feat(azure): add azure_ai/grok-4.7 and update grok-4.6 input price by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44937
- fix(projects): show Projects to team and org admins and scope it correctly by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41325
- fix(model_prices): drop /v1/batch from gemini/gemini-nano-banana-2.1 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44940
- chore: bump litellm-enterprise 0.1.73 -> 0.1.74, litellm-proxy-extras 0.4.105 -> 0.4.106, litellm 1.105.0 -> 1.106.0
  by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44942
- fix(cost): price batch image output tokens at the batch image rate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44897
- fix(lens): refresh open traces without claiming session completion by @moe-berri in
  https://github.com/BerriAI/litellm/pull/44900
- fix(proxy): bound daily spend rollup row-lock waits with lock_timeout and requeue 55P03 by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44450
- feat(otel): trace auto-router configuration and classifier failures by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44926
- feat(lens): add Copy for agent to investigation details by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44945
- fix(proxy): resolve oidc/ pass-through credentials on every request by @nilpntr in
  https://github.com/BerriAI/litellm/pull/44577
- feat(lens): add datasets built from real traces by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44765
- feat(lens-ui): replace the conversation view with a thread view by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44947
- fix(cli): show full-session auto-router cost comparison by @tin-berri in https://github.com/BerriAI/litellm/pull/44959
- fix(lens): show the first user message as the run input by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44958
- fix(terraform): keep unconfigured allowed_routes plan-known and unsent by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/44487
- test(e2e): add enum values, auto-discovering label gates and secret hiding for e2e metadata by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44949
- fix(proxy): stop logging license values during verification by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44956
- refactor: expose core private helpers under public names by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44871
- test: fix shared-provider discovery, Codex catalog size and generated master key mismatches in CircleCI suites by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44905
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44975
- feat(mistral): add Mistral Large 4 (Le Chonk) support by @moyai-berriai[bot] in
  https://github.com/BerriAI/litellm/pull/44870
- fix(responses): preserve prompt cache reuse in chat bridge by @sorgfresser in
  https://github.com/BerriAI/litellm/pull/42281
- fix(mcp): keep worker MCP configurations consistent via a catalog revision by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42568
- fix(ui): give Lens traces a flush toolbar layout by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44972
- fix(ci): generate a master key for the migration startup jobs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44978
- feat(mcp): add portable catalog pagination by @joshua-berri in https://github.com/BerriAI/litellm/pull/44446
- fix(exceptions): map upstream 402 to PaymentRequiredError and cool down 402 deployments by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44879
- feat(claude_code_gateway): issue rotating refresh tokens and a revocation endpoint by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44635
- fix(azure): set kimi-k2.7-code deprecation date from the models list API by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/44986
- fix(docker): pin openssl-3.6-dev in the pgbouncer-builder stage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44991
- feat(bedrock): add kimi k3 india cross-region row by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44990
- fix(azure): sync azure openai audio, realtime and image prices with azure pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44992
- test: move whole-unit legacy test files into tests/unit and delete dead skips by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44807
- fix(bedrock): forward each Nova Sonic assistant sentence once over the realtime API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44987
- test(mcp): run the static root path issuer discovery test in-process by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44988
- fix(realtime): skip guardrail VAD session.update injection for transcription sessions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44843
- fix(ci): stop deferred pydantic builds leaking caller locals and add the missing Lens FK migration by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44981
- fix(ui): render team_metadata_schema keys as fixed labels by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41482
- fix(vertex-ai): correct input_cost_per_second on gemini-3.5 transcribe-live and live-translate by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45002
- revert(docker): unpin openssl-3.6-dev in the pgbouncer-builder stage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44997
- test(mcp): set server_id on openapi local fake tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44998
- ci: run integration-mcp on an xlarge machine by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44608
- refactor: expose public hidden_params accessors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44668
- fix(azure): date claude-opus-5-5 and sonnet-5-5 and fill azure/eu/gpt-6-astra limits by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45018
- refactor: remove fresh tech debt from the 2026-10-06 window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45017
- ci: give the database-backed CircleCI jobs their own Postgres by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45007
- test(proxy): make the stagger-offset and linear-dedup guards independent of runner identity and load by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45031
- refactor(types): replace Any with proven types in 16 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45029
- fix(auth): clear the recent-miss user memo when /user/new creates the user by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45020
- fix(health): attribute background health check results to their own deployment by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44982
- fix(ollama): turn streamed prompt-based JSON tool calls into real tool calls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45053
- fix(bedrock): update GovCloud OpenAI prices, add GPT-6 Astra ultrafast tier and Titan Image v2 EOL by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45077
- fix(cost-map): add us data residency multiplier to anthropic claude-opus-5-5 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45078
- refactor(llms): expose public names for private provider helpers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45037
- fix(bedrock): add 2027-03-30 deprecation date to DeepSeek R1 and Qwen3 Coder rows by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45089
- fix(proxy): opt-in Redis hash-tag grouping for v3 rate limiter by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45085
- fix(bedrock): take context and output limits from the Bedrock model cards by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/45091
- fix(tests): match the lowercased bind error in the owned-proxy port-race retry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45097
- test(e2e): tag llm_translation tests with Subject metadata and record harness steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44950
- test(e2e): tag claude_code cells with Subject metadata and record CLI driver steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44961
- test(e2e): tag management tests with Subject metadata and record management client steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44962
- test(e2e): tag guardrails and logging tests with Subject metadata and record client steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44963
- fix(caching): skip the cache past max_messages and keep tool_result text in semantic prompts by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43878
- test(e2e): tag router, batches and mcp tests with Subject metadata and record client steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44964
- test(e2e): tag the remaining quota_management tests and record budget and spend client steps by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44966
- fix(router): preserve native baseline identity and accounting by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44960
- test(integration): scope the team-scoped models upstream check to its own model by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45106
- fix(prometheus): add model_group label to end-to-end latency metrics by @ahamedshaik16 in
  https://github.com/BerriAI/litellm/pull/44860
- test(mcp): fix stale bridge-hook, applied-guardrails and pagination-revoke integration tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45008
- test(observability): wait for warm-up spend rows in capped and count only the post-wipe half in X4 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45006
- fix(cost-map): lower anthropic claude-sonnet-5-5 cache read price by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45113
- fix(prompt-caching): default injected /v1/messages breakpoints to implicit lookup by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/45121
- test(integration): turn the model-info refresh off in every integration proxy config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45104
- test(e2e): let the realtime send step accept input audio buffer frames by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/45127
- feat(model_prices): add claude-haiku-5-5 model pricing by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/45108
- fix(realtime): run transcript guardrails on raw-path transcription sessions with a transcription-safe block by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44844
- test(integration): hold the wire barrier until the test releases it or the wire closes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45124
- fix(vertex-ai): correct claude-haiku-5-5 thinking and forced tool flags by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45116
- feat(helm): allow custom labels, annotations, command and args on migrationJob by @ankitasahni511 in
  https://github.com/BerriAI/litellm/pull/42242
- test(e2e): tag a2a, access_control, other, secret_manager and migrations tests with Subject metadata by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/44965
- fix(azure): correct azure_ai/claude-haiku-5-5 forced tool use and thinking flags by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45114
- perf(lens): claim worker jobs from an indexed due queue instead of scanning every lens by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45095
- perf(lens): prune ClickHouse partitions when sampling and sample in one pass by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45087
- fix(logging): bound data URI regex so base64 truncation stays linear by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45132
- perf(lens): bound single trace reads by the sampled start time by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45088
- feat(lens-ui): show findings ranked by priority with frequency and highlighted evidence by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45143
- fix(ollama): answer in text after a tool result and cover ollama e2e on all three endpoints by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45079
- fix(openai-compat): send provider attribution headers on the default SDK path (+ Perplexity) by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/44291
- ci(codeql): run the default suite on full scans and security-extended on PRs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45149
- feat(lens): flag traces with global System 1 signals by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45094
- feat(ui): configure Anthropic workload identity federation from the dashboard by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44889
- feat(guardrails): add logging_only_scope to observe input, output, or both by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43695
- test: move the unit half of 126 mixed legacy files into tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45090
- fix(model_prices): consolidate claude-haiku-5-5 over-100k pricing and capability flags by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45151
- feat(ui): add auto-router usage and savings table by @tin-berri in https://github.com/BerriAI/litellm/pull/45152
- refactor(rust-bridge): unify native call inputs and Messages settings by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45126
- test(e2e): move the harness self-tests out of tests/e2e by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/45172
- test(e2e): record steps for raw transport calls and poll helpers by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/45150
- feat(lens): link traces to the conversation that started them by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45169
- fix(router): resume sync streaming fallbacks without retrying primary by @amarrtech in
  https://github.com/BerriAI/litellm/pull/43959
- feat(guardrails): extend Akto guardrail to responses, MCP tools, attachments and masking by @rohan-akto in
  https://github.com/BerriAI/litellm/pull/44343
- fix(streaming): stop re-wrapping a bridged stream's MidStreamFallbackError by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44989
- fix(proxy): evict cached user on every proxy for tpm/rpm updates and edit limits in the users UI by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44130
- perf(lens): classify signals within seconds of a trace finishing by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45186
- feat(proxy): add denied_passthrough_routes deny list for custom pass-through endpoints by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/44924
- fix(responses): keep prompt_cache_breakpoint markers in the chat to responses bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44119
- fix(mcp): preserve client application type during registration by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45159
- feat(mcp): rate limit all MCP operations and add server-level rpm by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44600
- fix(ci): align misc unit tests with NativeCall bridge and widened e2e diff gates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45180
- fix(types): serialize deferred pydantic schema builds across threads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45034
- fix(anthropic): normalize images for provider token counting by @tin-berri in
  https://github.com/BerriAI/litellm/pull/45185
- feat(lens): scope traces to one agent with a header picker by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45202
- chore(codeowners): replace kerry-berri with kerrylu-berri by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45173
- test: delete 73 legacy tests covered by e2e, unable to fail, or dead in CI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45195
- feat(lens): isolate ingestion and investigations in a Rust service by @moe-berri in
  https://github.com/BerriAI/litellm/pull/45148
- fix(mcp): honor scoped cache freshness by @joshua-berri in https://github.com/BerriAI/litellm/pull/45165
- chore(ui): bump next to 16.3.8 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/45207
- refactor(rust-bridge): share field and response marshaling by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45187
- fix(lens): preserve numeric tags and report OTLP error codes by @moe-berri in
  https://github.com/BerriAI/litellm/pull/45206
- fix(scheduler): remove a request's queue entry once it stops waiting by @RachelHuangZW in
  https://github.com/BerriAI/litellm/pull/43061
- fix(vertex_ai): dial the multi-region Live API host for realtime sessions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45166
- feat(proxy,ui): add Moyai to the view switcher with quick connect by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45196
- fix(ci): restore vertex model sets mutated by get_optional_params tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45209
- feat(decisions): add the OpenAI Decisions spec types and the System One translation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45129
- fix(anthropic): let /v1/messages mid-stream failures reach the proxy failure boundary by @Winoren in
  https://github.com/BerriAI/litellm/pull/44800
- test: remove dead imports and helpers left behind by legacy test deletion by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45208
- fix(vertex-ai): halve claude-sonnet-5-5 cache read price by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45217
- fix(anthropic): fail closed when a token-file or inline-token federation credential is missing a rule or organization
  id by @mateo-berri in https://github.com/BerriAI/litellm/pull/45178
- fix(bedrock): map Scheduled batch jobs to in_progress on retrieve by @mrinal-berri in
  https://github.com/BerriAI/litellm/pull/45157
- feat(ui): redesign usage page with stacked model and agent charts by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45221
- fix(bedrock): lower claude sonnet 5.5 cache read price to the aws offer index by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45216
- fix(responses): keep cache breakpoints on blocks the bridge stringifies by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/40032
- fix(bedrock_mantle): lower claude sonnet 5.5 cache read price to match bedrock runtime by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45223
- fix(ui): address usage redesign review findings by @ishaan-berri in https://github.com/BerriAI/litellm/pull/45229
- perf(lens): faster trace opens and list pages at scale by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45228
- refactor(proxy): expose public names for private proxy helpers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45170
- fix(ollama): one stream id, 400 on non-text tool content, separated tool results, no empty message item by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/45177
- feat(lens): simplify deployment and first trace setup by @moe-berri in https://github.com/BerriAI/litellm/pull/45230
- fix(proxy): traceparent/baggage fallback must not override caller metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43688
- fix(proxy): accept router-wide default_litellm_params in required-param validation by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/44483
- fix(proxy): keep idle responses websockets open until a configurable session limit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44433
- fix(lens-ui): open traces on the top-level step and stop showing model names as input by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45254
- refactor(decisions): dispatch /v1/decisions through provider configs and the shared HTTP handler by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45130
- feat(lens): show agent, user and slack thread first in the run header by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45261
- fix(proxy): declare the Moyai settings write's service target and allowlist its routes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45220
- feat(lens): show end-user feedback on traces, stored in ClickHouse by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45171
- fix(proxy): admit litellm_proxy/hosted_vllm in provider-endpoint discovery by @mayuriphad in
  https://github.com/BerriAI/litellm/pull/38617
- feat(decisions): serve System One format at /v1/systemone and OpenAI format at /v1/decisions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45184
- feat(decisions): add OpenAI as a Decisions provider behind a shared decisions format by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45214
- feat(lint): add LIT015 requiring pydantic models to be frozen by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42348
- fix(router): keep include_fallback_errors off the provider call on the sync Router path by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45218
- fix(router): honor a per-request fallbacks list on a mid-stream fallback by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45227
- fix(responses): map input_audio blocks in the chat-to-Responses bridge by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45224
- fix(proxy): answer a rejected websocket handshake without crashing the HTTP exception handler by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45251
- ci(lint): gate every rule on its merge-base count and cap Anys at a fixed total by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40193
- test(e2e): cover responses API gaps on gemini, azure, compact and context management by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45248
- chore: bump litellm-proxy-extras to 0.4.107 and litellm-enterprise to 0.1.75 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45291
- test(integration): boot owned proxies with a readiness-sized worker healthcheck budget by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45292
- fix(utils): make supports_audio_output read the supports_audio_output cost-map key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45294
- fix(lens): refresh runs until gateway costs are complete by @tin-berri in
  https://github.com/BerriAI/litellm/pull/45105
- fix(lint-gates): fail on an empty base scan instead of blaming the change for every violation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45314
- refactor(proxy): type fresh Moyai connect helpers and drop MCP rpm getattr by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45315
- revert(lint-gates): accept an empty base scan again, since zero violations is a legitimate count by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45319
- fix(bedrock_mantle): send OpenAI explicit prompt cache breakpoints for GPT-5.6 and newer by @msdianprince-7 in
  https://github.com/BerriAI/litellm/pull/38729
- test: make 77 legacy live tests offline in litellm_utils, router_unit and responses dirs by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45298
- test: move 81 legacy live tests in pass-through, spend, batches, audio, search, guardrails, image and ocr dirs offline
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45288
- feat(ui): add TypeSafe and Strands Decider to the Add Model provider list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45335
- feat(mcp): support upstream OAuth client metadata identities by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45231
- fix(proxy-extras): name the database error when the Lens rename check cannot run by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45341
- test(integration): run the response cache tool-call tests on a proxy without the message cap by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45350
- fix(logging): skip sync success callbacks for internal sub-calls, deflake RAG and Langfuse tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45345
- fix(azure): move sora-2 retirement date to the later Models API date by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45355
- fix(lens): block teamless feedback writes and fix retention test by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/45266
- fix(ci): trim rust-test debuginfo so the job fits on the runner disk by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45318
- fix(ui): list only catalog models in the Add Model picker by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44877
- feat(rust): add standalone typed LLM wire contracts by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45188
- test: delete 34 legacy tests already covered by e2e by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45340
- fix(responses): keep tool_result next to tool_use on Anthropic previous_response_id continuations by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45322
- test: realign stale decisions and lens tests with merged behaviour by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45346
- feat(prometheus): expose per-project per-model rate limit allowed and used gauges by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43561
- fix(mcp): preserve elicitation context and report relay failures by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45255
- docs(rust): add ADRs for the Rust core by @nate-berri in https://github.com/BerriAI/litellm/pull/45205
- test: move 76 live top-level tests to offline unit and integration coverage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45352
- fix(proxy): mark background responses stale_expired when provider returns 404 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41724
- fix(bedrock): take context, output limits and EOL dates from the Bedrock model cards by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45409
- chore(cost-map): add openai gpt-6.1-sol ultrafast tier prices from the pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45408
- fix(bedrock_mantle): take gpt-oss output limits and EOL dates from the Bedrock model cards by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45417
- fix(rust): path-qualify attribute aliases so rust-analyzer resolves them by @nate-berri in
  https://github.com/BerriAI/litellm/pull/45416
- fix(proxy): use budget reset window for projected spend alerts by @Solomon-mithra in
  https://github.com/BerriAI/litellm/pull/31942
- test(proxy): audit the websocket rejection log on every live route by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45293
- fix(proxy): retry lock-timed-out daily spend batches in place so the shutdown flush keeps them by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45273
- fix(vertex_ai): forward the inline-tools-2026-09-15 beta to Vertex and Anthropic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45297
- feat(fireworks_ai): forward the LiteLLM user id as user behind fireworks_forward_user_id by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/45265
- fix(model_prices): add Bedrock flex prices, Anthropic web search flags, Gemini shutdown dates, OpenRouter alias drift,
  Mistral Large 4 context by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44910
- feat(voyage): rebrand to VoyageAI by MongoDB and route MongoDB keys to ai.mongodb.com by @fzowl in
  https://github.com/BerriAI/litellm/pull/41812
- feat(gemini): accept file content blocks with video_metadata on multimodal embeddings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45305
- feat(rust): add the Anthropic beta header policy by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/45419
- test(decisions): post System One bodies to /v1/systemone in the translation bases by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/45327
- fix(ci): drop the publicly known master key prefix from the voyage routing test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45431
- feat(guardrails): per-mode stream_scope with bedrock stream and pass-through fixes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43801
- refactor(python-bridge): take NativeCall directly and fold routes into per-route folders by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45413
- fix(lens): prevent progress updates from starving analysis budget reservations by @moe-berri in
  https://github.com/BerriAI/litellm/pull/45432
- refactor(rust): derive strum VariantArray and string conversions by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45434
- chore(decisions): remove the System One converters and OpenAI spec types left dead by #45214 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45442
- feat(spend_logs): configure which metadata fields are stored in LiteLLM_SpendLogs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44659
- fix(ui): show the Add Model picker once the model catalog loads after a provider is picked by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/45426
- fix(rust): add the inline-tools-2026-09-15 beta to AnthropicBeta by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45439
- fix(bedrock): count tokens on bedrock-mantle when bedrock-runtime cannot count a Claude model by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45317
- fix(ui): link model access group chips to the access group filter by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45402
- fix(proxy): accept team-scoped models by their public name on POST /fallback by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45455
- fix(otel): emit OpenInference tool calls and metadata on Arize OTel v2 spans by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43698
- test(ui-e2e): update usage page selectors after the #45221 redesign by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45347
- test: replace 61 live logging and otel tests with offline unit and integration coverage by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45362
- fix(bedrock): remove the bare xai.grok-4.7 cost-map row that AWS cannot invoke by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45460
- test: make 38 legacy live base-class translation tests offline by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45351
- fix(bedrock): split the <reasoning> tag for gpt-oss only on native Chat Completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44432
- feat(ui): add Cmd+K command palette with key search by @ishaan-berri in https://github.com/BerriAI/litellm/pull/45456
- test(streaming): expect the unwrapped provider error in bridged /v1/messages error frames by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45465
- refactor(python-bridge): derive NativeCall extraction by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45449
- refactor(python-bridge): ship a signature base and read the resolved call by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/45450
- fix(cost-map): update baseten DeepSeek-V4.1-Flash-Fast cache read price and max output by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45468
- ci(unit): add unit passed collector job and fold proxy-db shards into test-unit.yml by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45466
- feat(guardrails): support logging_only mode for the Akto guardrail by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/45461
- fix(router): drop the encrypted reasoning a fallback hop's target cannot decrypt by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45393
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45469
- fix(cli): pin pi compat flags so lite pi stops sending store to Anthropic models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40739
- feat(bedrock): add twelvelabs pegasus 1.5 inference profiles by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/45477
- feat(sdk): build core from an independent packaging manifest by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/44340
- fix(proxy): save file details for every batch output file so they list and retrieve by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41761
- fix(bedrock): remove the bare openai.gpt-6.1-sol cost-map row that AWS cannot invoke by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45479
- refactor(sdk): separate core AWS and tokenizer dependencies by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/44447
- fix(router): match deployment pricing ids against the cost map only within the deployment's provider by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45472
- fix(bedrock): add gpt-6.1-sol ultrafast tier prices from the Bedrock model card by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45482
- fix(ci): import seed_tracing_fixtures from the pytest scripts path in rust trace tests by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45485
- fix(bedrock): take gpt-6.1-sol context window from the Bedrock model card by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/45488
- feat(ui): add the evaluation mode to the Add Model form by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45481
- feat(mcp): translate input requests and bind continuations by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45464
- fix(bedrock): add the claude-sonnet-4-5 EOL date from the Bedrock model card by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/45496
- fix(token_counter): price a base64 PDF document per page instead of as one image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45301
- ci: render lint, unit and smoke checks as <tier> / <job> with one collector per tier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45480
- test(routing): wait on deployment registration instead of boot model-info traffic by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/45267
- fix(anthropic): count a leading system run through count_tokens' system parameter by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45463
- ci: run only integration jobs on PR CircleCI pipelines and move router and guardrails suites to GHA by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45509
- test: update stale MCP call_tool and usage card assertions, add timeout headroom to request-log index boot test by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45523
- feat(credentials): add display_name and make credential_name immutable on PATCH by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43148
- fix(ui): let the model picker remove selections that are no longer available by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43944
- refactor(proxy): inject one UTC clock read per operation into gateway tracking, PTU rollup and Mavvrik export by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45520
- refactor(proxy): inject the clock into the v1 parallel request limiter and pin it in its tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45522
- chore: bump litellm-enterprise 0.1.75 -> 0.1.76, litellm-proxy-extras 0.4.107 -> 0.4.108 by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/45534
- feat(ui): configure OpenAI workload identity federation from the LLM Credentials and Add Model forms by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/45528
- fix(mcp): never forward the caller's LiteLLM key to MCP servers by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45401
- ci: run every build_and_test job in every CircleCI pipeline (#43152) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/45651
- feat(decisions): backport Microsoft-Decision-1 and the decision models Admin UI to rc/1.106.0 (#45639, #45673, #45654,
  #45717) by @mateo-berri in https://github.com/BerriAI/litellm/pull/45735
- feat(ui): backport the System One request form to rc/1.106.0 (#45721) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45739
- feat(guardrails): backport the logging_only scope split to rc/1.106.0 (#45709) by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/45782
- fix(ui): backport modal backdrop fix to rc/1.106.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/45877
- feat(guardrails): backport the decision model guardrail to rc/1.106.0 (#45663) by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/45888
- fix(credentials): backport credential edit fixes to rc/1.106.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/45890
- fix(mcp): backport request-local guardrail bearers to RC 106 by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45901
- feat(decisions): backport the rest of the decisions and System One launch to rc/1.106.0 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/45891
- feat(ui): backport the Home page dashboard root to rc/1.106.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45911
- feat(ui): backport decision auto-router setup to 1.106 by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45916
- fix(home): serve the bundled whats_new.json by default on rc/1.106.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45922
- feat(ui): backport the form-first Decisions playground restyle to rc/1.106.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45929
- chore: rebuild Admin UI bundle for rc/1.106.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45930
- fix(ui): backport Decisions yes / no answer type label to rc/1.106.0 (#45931) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45933
- feat(ui): backport #46260 Home What's new from day 0 support blog posts to rc/1.106.0 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/46309
- fix(guardrails): backport #46086 to rc/1.106.0 by @mateo-berri in https://github.com/BerriAI/litellm/pull/46383
- fix(prometheus): backport #46267 to rc/1.106.0 by @yucheng-berri in https://github.com/BerriAI/litellm/pull/46491
- feat(decisions): backport #45474, #45811, #45734, #46594, and #46596 to rc/1.106.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/46628
- fix(proxy): backport #46408 to rc/1.106.0 by @mateo-berri in https://github.com/BerriAI/litellm/pull/46827
- fix(caching): backport #45784 and #46488 to rc/1.106.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/47006
- test(e2e): backport three stale e2e test fixes from main to rc/1.106.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/47229

## New Contributors

- @Bernedotcom2312 made their first contribution in https://github.com/BerriAI/litellm/pull/42141
- @jimaldon made their first contribution in https://github.com/BerriAI/litellm/pull/40924
- @SteffanWolter made their first contribution in https://github.com/BerriAI/litellm/pull/40108
- @wakqasahmed made their first contribution in https://github.com/BerriAI/litellm/pull/42213
- @Aasif-Multani made their first contribution in https://github.com/BerriAI/litellm/pull/44183
- @joeym82956 made their first contribution in https://github.com/BerriAI/litellm/pull/44318
- @kohjunhao made their first contribution in https://github.com/BerriAI/litellm/pull/44173
- @ninadphalak made their first contribution in https://github.com/BerriAI/litellm/pull/42645
- @anniejeng made their first contribution in https://github.com/BerriAI/litellm/pull/44278
- @yamaceay made their first contribution in https://github.com/BerriAI/litellm/pull/39122
- @hektorjg made their first contribution in https://github.com/BerriAI/litellm/pull/44508
- @nilpntr made their first contribution in https://github.com/BerriAI/litellm/pull/44577
- @sorgfresser made their first contribution in https://github.com/BerriAI/litellm/pull/42281
- @ankitasahni511 made their first contribution in https://github.com/BerriAI/litellm/pull/42242
- @amarrtech made their first contribution in https://github.com/BerriAI/litellm/pull/43959
- @rohan-akto made their first contribution in https://github.com/BerriAI/litellm/pull/44343
- @RachelHuangZW made their first contribution in https://github.com/BerriAI/litellm/pull/43061
- @Winoren made their first contribution in https://github.com/BerriAI/litellm/pull/44800
- @mayuriphad made their first contribution in https://github.com/BerriAI/litellm/pull/38617
- @Solomon-mithra made their first contribution in https://github.com/BerriAI/litellm/pull/31942

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.105.0...v1.106.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.105.1
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.105.1/cosign.pub \
  ghcr.io/berriai/litellm:v1.105.1
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(proxy): backport #44243 and #44508 to stable/1.105.x for v1.105.1 by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/46313

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.105.0...v1.105.1

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.105.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.105.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.105.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- feat(mcp): share compatibility-aware result conversion across tool surfaces by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43089
- fix(caching): propagate auth cache invalidation over Redis Cluster via a node-level pub/sub client by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43110
- feat(model-catalog): add Rust registry validation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43136
- test(rust): reorganize core crate tests and split cache and OCR suites by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43177
- fix(proxy): give SpendLogToolIndex its own share of the cleanup budget and log a per-run summary by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41768
- feat(rust): hand upstream response headers to the native Messages stream by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43178
- feat(testkit): agent clients for Claude Code, Codex and opencode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43181
- ci: run migrated unit selections on every event in legacy GHA shards by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43182
- test: move tests/test_litellm root and small trees into tests/unit by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43186
- fix(sso): gate /sso/debug routes behind ENABLE_SSO_DEBUG, off by default by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/43150
- refactor(framer): replace Framer trait with tokio-util codecs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43193
- fix(anthropic): surface Responses bridge stream failures as Anthropic error events by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43126
- test: move tests/test_litellm/llms into tests/unit/llms by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43191
- test: move tests/test_litellm integrations and secret_managers into tests/unit by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43194
- feat(mcp): configure protocol versions and capability discovery by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43169
- fix(proxy): record streamed /v1/responses container ownership before the response.completed frame by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43140
- fix(tests): drop the repeated UNIT_FLAG key in test_unit_shard_missing_paths by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43212
- fix(router): count provider budget spend on every API surface by @daqiangganjun in
  https://github.com/BerriAI/litellm/pull/38172
- fix(responses): fall back on pre-output stream drops, fail truncated streams, honor request_timeout by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43133
- fix(sentry): scrub PII and secrets inside object reprs and nested locals, add SENTRY_SEND_DEFAULT_PII opt-in by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43123
- fix(bedrock): surface a converse-stream 200 that decodes to no events as a 502 instead of an empty turn by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43213
- fix(jwt): let x-litellm-team-id select DB membership teams when the token also carries a team claim by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43206
- feat(integrations): add Databricks Zerobus trace logging callback by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42013
- fix(vertex_ai): keep legacy bucket_name in credential resolution and add GCS_BATCH_BUCKET_NAME env var by
  @mubashir1osmani in https://github.com/BerriAI/litellm/pull/42803
- feat(xai): add native xAI batches and files support by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42812
- fix(proxy): send a real error event when a /v1/messages stream fails by @4refael in
  https://github.com/BerriAI/litellm/pull/41826
- fix(logging): redact raw_request when turn_off_message_logging is set in the proxy config by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43219
- fix(router): parse the classifier verdict out of surrounding prose instead of falling to the default tier by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43215
- test(zerobus): move tests into active CI selection by @tin-berri in https://github.com/BerriAI/litellm/pull/43235
- fix(proxy): keep the submitted body out of 422 validation errors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43231
- test: move tests/test_litellm core utils, routing, responses, caching and rust_bridge into tests/unit by @yuneng-berri
  in https://github.com/BerriAI/litellm/pull/43199
- chore(cost-map): add fireworks us-only deepseek v4.1 flash priority prices by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/43247
- chore(cost-map): sync openrouter prices and add perceptron-mk1.5 by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43246
- fix(cost-map): correct fireworks_ai deepseek-v4p1-flash pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43253
- feat(openrouter): add typesafe/jev-router to the cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43248
- chore(cost-map): add fireworks priority prices for muse glimmer 30b and deepseek v4 flash vision exp by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43252
- refactor(rust): move credential inheritance and SDK limits into a driver preflight by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43259
- fix(router): hold Responses lifecycle events until output so a pre-output fallback announces one response by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43238
- refactor(http): hand out an owned Client and route all providers through the pool by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43245
- test: fix stale and state-leaking tests red on scheduled CircleCI by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43266
- fix(cost-map): retirement dates, chatgpt reasoning flags, bing pricing, bedrock mantle and mythos, azure gpt-5.6
  alias, anthropic batch rates, new nebius, openrouter and xai rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42951
- refactor(rust): promote anthropic messages out of experimental_pass_through by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43269
- test: stop CI tests from downloading tokenizer files and images by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43257
- fix(rust): preserve nested optional import failures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43265
- ci: drop main and litellm_* branch filters from the CircleCI litellm-main workflows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43272
- feat(proxy): email alerts at configured percentages of a team member budget by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42665
- fix(callbacks-legacy-python): traverse and release the retained headers dict by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43274
- test(integration): port langfuse callbacks-in-db coverage to the local harness by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43282
- test(e2e): accept the otel cost write as a linked root trace by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42931
- test: finish the non-proxy half of tests/test_litellm by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43281
- refactor(rust): prepare inference and auth foundations for the gateway by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43287
- feat(rust): add config, router and gateway crates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43289
- fix(cost-map): remove duplicate openrouter/perceptron/perceptron-mk1.5 entry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43273
- fix(e2e): resolve the blank-S3 gateway repo root from the litellm package location by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42911
- test(integration): run the Langfuse DB-callback test on its own scratch database by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43288
- refactor(rust): expand logging and test coverage across gateway and Anthropic messages by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43295
- refactor: daily fresh tech debt cleanup, rolling PR (2026-09-25) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43151
- test(proxy_behavior): scope the management proxy fixture to its package so its spend monitor cannot race the spend
  tests by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43302
- fix(cost-map): registry audit 2026-09-26, MAI-Image-2.5-Flash price, Databricks Claude Opus 5.5, Azure Foundry
  retirement dates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43254
- fix(cost-map): price fireworks deepseek v4.1 flash at the prices api value by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/43311
- fix(ci): stop stale CI reds, keep unit tests off the host env, retry CyberArk policy conflicts by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43294
- fix(otel): detach post-response service spans by request phase, name redis spans by operation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43237
- test(e2e): assert only litellm-owned batch behavior and move the blank S3 env pin to an integration test by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/43321
- test(integration): pin the team-admin status-code matrix across every management route by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/43249
- feat(proxy): add fail_closed_rate_limit_enforcement to reject requests with 503 while Redis rate limit counters are
  unreachable by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43251
- fix(responses): run stream failure and success hooks on the iterating loop instead of blocking it by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43270
- fix(guardrails): block private destinations in custom code http_request and bound guardrail execution time by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43280
- feat(sail): add Sail as a provider with service_tier mapped to its completion window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42840
- test(mcp): pin server resolution and authorization behavior by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43261
- refactor(anthropic): rename experimental_pass_through to pass_through by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43329
- refactor(mcp): add shared server resolver without changing callers by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43262
- ci: fail on new unbounded SQL IN lists and add a Prisma chunking helper by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42629
- test(logging): drain the logging worker after each logging callback test so no later test inherits its events by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43344
- feat(guardrails): scan retrieved vector store chunks with the request's pre-call guardrails by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43271
- fix(mcp): adopt shared server resolution and caller authorization by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43263
- fix(s3_v2): upload fresh events first, drop terminal failures and hour-old retries by default, opt-in adaptive
  concurrency by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43022
- feat(proxy): add maximum_daily_tag_spend_retention_period cleanup setting by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39221
- fix(cost-map): sync OpenRouter, Together, Cohere and Azure AI registry values with official sources by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43337
- docs(pr-template): add the backport-stable label only for a P0 regression by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43351
- fix(params): keep _litellm_* kwargs out of provider request bodies by construction by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43221
- test: remove substring guard test_default_api_base by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43355
- ci: cut CircleCI wall time without loosening test isolation by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43347
- fix(cost-map): correct azure gpt-4o-mini tts, transcribe, alias and MAI-Image-2.5 prices by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43357
- fix(tests): stop VCR recording and replaying a test's own localhost upstream by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43346
- test(integration): group /v1/messages contracts under tests/integration/messages_endpoint by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43352
- fix(params): validate stream_chunk_size once, before any provider call by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43222
- fix(openai): exclude fine-tuned and custom gpt-5-chat aliases from gpt-5 reasoning path by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43185
- fix(langtrace): deliver spans to app.langtrace.ai/api/trace with x-api-key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43322
- fix(caching): stand default cache points down when extra_body hides a direct client mark by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43341
- fix(mcp): report reachability without stored credentials by @tin-berri in
  https://github.com/BerriAI/litellm/pull/43240
- fix(mcp): align hub publication status and controls by @tin-berri in https://github.com/BerriAI/litellm/pull/43241
- chore(cost-map): sync openrouter prices for deepseek, minimax, qwen and glm rows by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43384
- chore(cost-map): drop stale cache hit field from openrouter deepseek-v4-pro-0813 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43389
- fix(responses): stream guardrail pre-call block as SSE with a typed output item by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42507
- feat(e2e): read management routes back from the control plane replicas by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43373
- feat(rust): add the openai_like chat config foundation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43379
- feat(router): opt in to prompt-cache cost routing by @tin-berri in https://github.com/BerriAI/litellm/pull/43232
- feat(otel): add SigNoz preset for OpenTelemetry v2 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43296
- feat(cli): reuse saved agent setup and add reconfigure by @tin-berri in https://github.com/BerriAI/litellm/pull/43392
- fix(streaming): keep litellm Usage on text-completion usage chunks by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43047
- fix(vertex_ai): consider tools when validating context caching min tokens by @agustin18 in
  https://github.com/BerriAI/litellm/pull/43319
- fix(anthropic): drop thinking blocks with empty thinking text, not just missing signature by @shoemoney in
  https://github.com/BerriAI/litellm/pull/38049
- test(e2e): report batch cleanup leftovers as a plain UserWarning by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43405
- fix(tools): salvage concatenated JSON tool call arguments by @kumarpriyanshu09 in
  https://github.com/BerriAI/litellm/pull/43260
- fix(gemini): forward seed to the Gemini API instead of rejecting it by @YaseenBashaT in
  https://github.com/BerriAI/litellm/pull/43197
- fix(vertex_ai): make Gemma fake streams work with traced Responses by @stewartpark in
  https://github.com/BerriAI/litellm/pull/43147
- fix(responses): emit the reasoning item on streaming /v1/responses for signature-only thinking by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43414
- fix(anthropic): forward the per-turn-control beta to Azure AI Foundry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43415
- test(vertex_ai): assert the usage the Gemma responses stream actually reports by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43422
- fix(bedrock): keep the provider status code on unprocessable image errors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43416
- fix(vertex_ai): stop importing the vertexai SDK in partner-model completion by @anmolg1997 in
  https://github.com/BerriAI/litellm/pull/42274
- fix(token_counter): count Gemini function_declarations tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43417
- refactor(types): replace Any with proven types in 5 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43304
- chore(cost-map): update azure_ai/grok-4.6 input price from Azure pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43440
- chore(cost-map): add azure_ai/MAI-Cyber-1-Flash by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43446
- refactor(rust): share anthropic types, request helpers, and streaming contracts across crates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43426
- feat(rust): expand gateway configuration parsing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43460
- refactor(rust): share call lifecycle across route-owned inference by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43461
- feat(rust): add the HTTP host driver by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43462
- build(rust): package the gateway container by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43471
- refactor(rust): use shared execution in gateway inference by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43463
- fix(cost-map): add deprecation_date to together_ai Salesforce/Llama-Rank-V1 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43507
- feat(rust): support the HTTP Responses API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43464
- fix(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43506
- fix(cost-map): set together_ai gpt-oss-20b and gemma-4-31B-it deprecation_date to 2026-09-15 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43509
- feat(rust): add litellm-db and litellm-db-testing workspace scaffolding by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43504
- feat(rust): connect Python inference bindings to shared routes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43465
- feat(rust): add structured route lifecycle tracing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43466
- feat(rust): separate gateway authentication and authorization by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43467
- feat(rust): add virtual key storage contracts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43468
- feat(rust): add gateway UI login and sessions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43469
- feat(rust): add the MCP gateway by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43470
- refactor(rust): remove delivery routing abstraction by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43514
- feat(azure): add mistral ocr pricing and azure max output limits by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43530
- refactor: clean up fresh tech debt from 2026-09-27 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43538
- refactor(types): replace Any with proven types in 8 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43551
- test(rust): enforce shared upstream error contract in wheel checks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43520
- fix(proxy): log key owner identity on expired key auth failures by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43105
- fix(cost-map): registry audit 2026-09-28, openai deep-research shutdown dates, azure deepseek v4.1 flash direct price,
  vertex gemini 3.8 live avatar price, drop azure_ai/muse-spark-1.3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43566
- security(proxy): keep team callback credentials out of the stored request body by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43217
- feat(model_prices): add claude-sonnet-5-5 model pricing by @krrish-berri-2 in
  https://github.com/BerriAI/litellm/pull/43586
- test(integration): pin org-admin status codes in the team-admin matrix by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/43592
- refactor(guardrails): fix agent 365 to the production endpoint and log the opt-in fail_open at error level by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43189
- fix(model_prices): correct Claude Sonnet 5.5 capabilities and provider keys by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43587
- test(unit): stop test modules from putting their own directory on sys.path by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43421
- refactor(rust): centralize host execution and compose callbacks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43515
- fix(proxy): unregister logging callbacks removed from the stored config by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43428
- chore(cost-map): take azure limits for deepseek-v4-flash-0731 and v3.2-speciale by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43597
- revert: "feat(proxy): server-side Team Usage export beyond the top-N key cap (#42996)" by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/43376
- fix(cost-map): add web search flag and model page source to anthropic claude-sonnet-5-5 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43584
- refactor(mcp): consolidate hub publication predicate by @tin-berri in https://github.com/BerriAI/litellm/pull/43394
- fix(provider): accept 2xx status codes in unified_access_group create by @Louis-Vauterin in
  https://github.com/BerriAI/litellm/pull/42461
- fix(panw_prisma_airs): honor experimental_use_latest_role_message_only on every request shape by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42447
- fix(cost-map): add Vertex batch cache prices to vertex_ai/claude-sonnet-5-5 by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43602
- revert: "feat(usage): search team keys beyond the top-N in the Team usage view (#42857)" by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/43377
- feat(providers): add Prism provider (internal copy of #40914) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41961
- test(integration): credential canary suite harness by @yucheng-berri in https://github.com/BerriAI/litellm/pull/43300
- feat(bedrock): add xai grok-4.7 pricing and sync llama, mistral large 2407 and minimax m2.5 prices by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43623
- ci: sync the weekly release cycle with Linear releases by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43636
- feat(cache): select Rust caching through explicit cache objects by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43601
- test(integration): credential canary slots for MCP and pass-through credentials by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43308
- test(integration): stored-config credential canary slots by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43309
- fix(guardrails): preserve Presidio output selection and restoration by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43401
- fix(ui): rename All Models tab to Deployed Models and model filters to All Proxy Models by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43638
- feat(mcp): scan and pin upstream tool descriptions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43283
- feat(cost-map): add bedrock_mantle rows for claude opus 5.5 and sonnet 5.5 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43647
- chore(codeowners): drop UI, migration, and CODEOWNERS self owners by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43653
- feat(fireworks_ai): route and list the auto, auto-instant and firerouter routers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43641
- feat: add model leaderboard page by @ishaan-berri in https://github.com/BerriAI/litellm/pull/43649
- fix(google_genai): preserve proxy_server_request in completion adapter by @hsm207 in
  https://github.com/BerriAI/litellm/pull/43536
- fix(otel): send cache and reasoning tokens in langfuse usage_details by @ankit373 in
  https://github.com/BerriAI/litellm/pull/43553
- fix(vertex_ai): forward the per-turn-control beta for per-message output_config by @DeviaVir in
  https://github.com/BerriAI/litellm/pull/43558
- fix(cost-map): add tool calling and reasoning flags, correct max output for nebius DeepSeek-V4.1-Flash by
  @Flexomatic81 in https://github.com/BerriAI/litellm/pull/43588
- fix(proxy): resolve model_group_alias in the zero-cost budget predicate by @fedaeho in
  https://github.com/BerriAI/litellm/pull/43512
- refactor: clean up fresh tech debt from 2026-09-28 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43674
- refactor(types): replace Any with proven types in 7 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43704
- docs(security): point readers to the security announcements mailing list signup by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43713
- refactor(rust): add shared llms wire type derives by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43730
- fix(router): stream /v1/messages lifecycle frames live when no fallback can take over by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43600
- feat(cost-map): add baseten DeepSeek-V4.1-Flash-Fast by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43735
- feat(guardrails): send a configured gateway_name from noma_v2 to Noma by @itaimodi in
  https://github.com/BerriAI/litellm/pull/43678
- chore(cost-map): add openai gpt-6.1-sol from the pricing page by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43738
- test(integration): callback credential canary slots C1-C3 and D5 by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43630
- test(integration): request-path credential canary slots D1-D4 by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43307
- test(integration): sweep proxy logs, metrics, a Datadog intake and the Logs drawer for credential canaries by
  @yucheng-berri in https://github.com/BerriAI/litellm/pull/43306
- chore(cost-map): add azure and openrouter gpt-6.1-sol rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43744
- test(proxy): classify every credential-bearing param for the canary suite by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43298
- fix(cost-map): lower fireworks up-to-4b size tier to the pricing page price by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43740
- fix(cost_calculator): bill chat per-second pricing once with a new cost_per_second field by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43614
- chore(cost-map): add openai gpt-6-astra ultrafast tier prices from the pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43745
- fix(autorouter): compare historical and new savings consistently by @tin-berri in
  https://github.com/BerriAI/litellm/pull/43348
- fix(model-prices): align Azure, Bedrock, Copilot, Gemini, Groq, OpenAI and OpenRouter entries with official docs by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43598
- fix(guardrails): enable explicit PANW MCP output scanning by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43109
- refactor(rust): orchestrate Messages route execution by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43719
- fix(streaming): keep the served service_tier on streamed chunks and spend rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42870
- feat(bedrock): add openai gpt-6.1-sol global and base rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43758
- perf(router): fetch cooldown state and usage counters in one Redis round trip by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43320
- perf(proxy): hold one spend counter batch across admission and across post-call accounting by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43369
- perf(responses): run aresponses through the async wrapper so the cache is read once by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43769
- fix(router): bind Claude Code background sessions to their auto-router by @tin-berri in
  https://github.com/BerriAI/litellm/pull/43767
- feat(bedrock): add openai.gpt-6.1-sol us geo cris and Mantle rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43763
- fix(proxy): recover session key owners from daily spend for usage attribution by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43642
- chore(cost-map): take azure context limits from models-sold-directly by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43759
- perf(proxy): one request-scoped Redis pipeline for auth, spend, rate-limit and routing reads by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43407
- fix(mcp): scope OpenAPI listings to the exact server prefix and drop upstream OAuth metadata when a server is saved by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43608
- perf(proxy): one post-call Redis pipeline per backend for spend, rate-limit, routing and response-cache writes by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43779
- fix(bedrock): set gpt-6.1-sol max output tokens to 131072 by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43782
- perf(proxy): refresh auth management objects through the request Redis pipeline by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43776
- feat(agents): add identity storage and validation contracts by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43720
- chore: bump litellm-enterprise 0.1.71 -> 0.1.72, litellm-proxy-extras 0.4.102 -> 0.4.103, litellm 1.104.0 -> 1.105.0
  by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43789
- fix(auth): give UI/CLI session tokens their own AES-GCM context and header-safe shape by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43790
- chore(deps): bump pyjwt, moment and brace-expansion to clear osv-scan by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43792
- fix(ui): surface x-litellm-call-id in Logs search, table and drawer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42436
- fix(proxy): look up hashed key names with two spend log rows per key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43656
- fix(cost-map): add deprecation_date to two together_ai nvidia rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43809
- test(ci): refresh retired OpenAI tool-call models by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43676
- fix(ui): keep MCP permissions visible after key, team and MCP server saves by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43810
- test(ci): repair MCP Responses and budget fixtures by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43788
- test(bedrock): accept regional aliases that inherit Converse routing by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43785
- fix(params): categorize internal param appropriately to prevent leaking into request by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43783
- perf(router): honour the cooldown read interval in the routing prefetch by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43815
- fix(router): carry per-request routing reads on context variables instead of public method kwargs by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43814
- fix(bedrock): add beta header for output config in message by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43778
- refactor: clean up fresh tech debt from 2026-09-29 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43830
- test(router): settle the shared logging worker before recording shadow callbacks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43847
- chore(model_prices): add Gemini Veo, Mistral and Azure Claude 4.5 deprecation dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43857
- fix(cost_calculator): bill ultrafast prompts above 272k at the ultrafast long-context rates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43764
- refactor(rust): centralize Python bridge execution wrappers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43871
- chore(cost-map): add openai gpt-image-2.5 batch prices from the pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43869
- chore(cost-map): add fireworks priority prices for ember-1, nemotron and glm 5.3 us rows by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43811
- fix(proxy): attribute completed batch cost rows to /batches in daily activity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43870
- fix(router): strip encrypted reasoning the pinned deployment cannot decrypt by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43781
- fix(cost_calculator): stop copying optional_params into response hidden params by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43637
- feat(pricing): add vertex_ai gemini-3.8 flash tts rows by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43876
- fix(proxy): keep request-body credentials out of stored spend-log requests by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/43635
- fix(ui): right-align money and count columns across tables by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/37889
- feat(agents): enforce authoritative agent permissions by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43721
- fix(proxy): strip caller credentials from websocket passthrough by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43855
- fix(ui): render access group MCP and agent selections as wrapping chips by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41228
- fix(responses): scan and mask top-level instructions with guardrails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43629
- feat(traces): add Rust storage foundation by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/43819
- feat(ui): agent traces tab on logs with timeline and otel setup guide by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/43891
- feat(otel v2): excluded_services opt-out for datastore spans on tenant destinations by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43278
- fix(traces): correct ClickHouse rollup partitioning, dedupe keys, and retention changes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43901
- fix(bedrock): keep applicable beta headers by @shrey-berri in https://github.com/BerriAI/litellm/pull/43829
- feat(agents): authenticate Entra identities and delegated requests by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43722
- fix(hosted_vllm): keep reasoning_content on replayed assistant messages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43599
- fix(proxy): delete large teams without per-member transaction fan-out by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42998
- feat(tracing): port OTLP ingestion to current trace foundation by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/43915
- feat(proxy): add native ROI calculator for gateway spend vs merged PRs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43669
- test(e2e): repair completion, SAIL, and spend-log fixtures by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43902
- test(s3_v2): pin async 5xx retry through the production AsyncHTTPHandler by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43080
- feat(ui): adopt the new LiteLLM logo and monogram by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43913
- fix(proxy): relay Azure passthrough body model groups through the router by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43896
- fix(proxy): register a UI-configured arize callback next to otel under OTel v2 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43906
- fix(transcription): honor base_url alias for Groq Whisper and report it as the api base by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43917
- feat(tracing): store spend in ClickHouse automatically by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/43928
- fix(packaging): keep wheel paths under Windows MAX_PATH for Store Python by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/43903
- feat(agents): add identity registration and dashboard controls by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/43723
- refactor(proxy): answer every team access check with TeamAccess.allows by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/43364
- test(bedrock): restore the AWS env after a failed live call in the auth tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43921
- feat(lens): analyze agent activity with a separate worker by @moe-berri in
  https://github.com/BerriAI/litellm/pull/43889
- fix(router): bill service tiers at catalog rates for custom-priced deployments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43890
- test(ci): refresh qualified retired OpenAI fixtures by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43938
- fix(anthropic): forward the dangerous-tool-use beta to Azure AI Foundry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43934
- test(proxy): scope user_api_key_auth overrides in proxy_server tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43952
- fix(wandb): set supports_vision true on GLM-5.3-Flash by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43951
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43950
- fix(grayswan): send request conversation and tool calls to post-call monitor by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43770
- fix(azure_storage): name Data Lake objects without base64 padding or slashes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43914
- fix(guardrails): treat an unknown straiker api_version as unset instead of skipping the guardrail by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43956
- chore(deps): bump gitpython and tornado, extend diskcache osv ignore to Nov 1 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43961
- fix(azure_storage): keep the DataLakeServiceClient alive until its TTL elapses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43082
- feat(proxy): record in spend logs whether a request used a client-forwarded Anthropic OAuth token by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43063
- test(ci): repair stale tests and move retired OpenAI text-completion fixtures by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43958
- feat(e2e): record each e2e test's steps, starting with ProxyClient by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42393
- feat(providers): add Cortecs as an OpenAI-compatible provider by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43872
- feat(ui): filter tags by name and description on the Tag Management page by @galovics in
  https://github.com/BerriAI/litellm/pull/42949
- fix(caching): write the response-cache SET to Redis at once instead of on the post-call batch by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43973
- test(e2e): typed per-test metadata for the e2e suite by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42044
- feat(guardrails): honor litellm_params.timeout in every HTTP guardrail by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43134
- chore(cost-map): add fireworks inkling priority prices from the prices api by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/43949
- chore(cost-map): add deprecation date for anthropic claude-sonnet-4-5 by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43898
- fix(cost-map): raise baseten DeepSeek-V4.1-Flash max output to 262144 by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/43916
- fix(proxy): restore pre-config-wins handling of pass-through endpoints by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43962
- feat(lens): investigate sampled traces and retain batch results by @moe-berri in
  https://github.com/BerriAI/litellm/pull/43942
- fix(guardrails): scan Responses API input in Azure Prompt Shield by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43786
- fix(guardrails): scan Responses API input in Azure Text Moderation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43965
- refactor: clean up fresh tech debt from 2026-09-30 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43993
- test: inject the HIBP client and the MCP loop clock so two backend tests stop flaking by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44007
- fix(cost-map): reprice fireworks deepseek v4.1 flash to the 2026-10-01 pricing update by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44024
- test(anthropic): native /v1/messages reasoning integration tests built on a captured Claude Code request by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43361
- fix(bedrock): add beta header for thinking display updates by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43832
- fix(proxy): preserve decision request bodies under token limits by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43920
- test(proxy): migrate DB and Redis backed proxy tests into tests/integration by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43996
- feat(lens): track worker spend through virtual keys by @moe-berri in https://github.com/BerriAI/litellm/pull/43989
- test(proxy): move auth, hooks, policy_engine and client tests into tests/unit/proxy by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43998
- fix(ui): give model leaderboard a distinct trophy icon by @moe-berri in https://github.com/BerriAI/litellm/pull/44036
- test(ci): repair stale tests and flaky CI infrastructure by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43983
- test(proxy): move management_endpoints, management_helpers and guardrails tests into tests/unit/proxy by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44003
- feat(ui): agent traces open in a side drawer with a chat-style run view by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/43972
- feat(s3_v2): add s3_partition_granularity option for hourly S3 folders by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43748
- refactor(lens)!: rename internal engine code and API by @moe-berri in https://github.com/BerriAI/litellm/pull/44034
- test(proxy): move utils, agent_endpoints and endpoint tests into tests/unit/proxy by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44006
- test(proxy): move proxy_server, _experimental and db tests into tests/unit/proxy by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44012
- test(proxy): move middleware, spend_tracking, pass_through, common_utils and root proxy tests into tests/unit/proxy by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44015
- test(proxy): delete the legacy proxy test tree and shard tests/unit/proxy by glob by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44018
- chore(deps): bump pypdf from 6.16.2 to 6.19.0 by @dependabot[bot] in https://github.com/BerriAI/litellm/pull/44033
- chore(deps): drop unused pytest-postgresql dev dependency by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44056
- docs(proxy): point mcp_server test references at tests/unit/proxy by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44055
- feat(ui): show daily token totals on the model leaderboard by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44044
- chore(lint): remove the LIT002 mutable-construction rule by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43971
- feat(vertex-ai): add vertex_ai/xai/grok-4.7 pricing by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44059
- feat(ui): drop the Beta badge from the Cost Optimization nav item by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43967
- test(e2e): bill Sail windows that synchronous calls can still use by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44058
- ci(circleci): test Redis behavior against local Redis and print short tracebacks by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44062
- fix(router): keep silent_model out of embedding provider requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44064
- fix(cost-map): add perplexity, openrouter, voyage and nebius models and fix registry metadata by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43907
- feat(tool-policies): show the user who owns the key that discovered a tool by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43892
- feat(proxy): gzip buffered responses for clients that accept it by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44052
- fix(auto-router): show actual and baseline spend for historical savings by @tin-berri in
  https://github.com/BerriAI/litellm/pull/44057
- refactor(proxy): inject tracing receiver and access context by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/44035
- feat: improve trace ingestion and trace details by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/43975
- fix(proxy): enforce key/team vector_stores allowlist on /v1/rag/query by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43953
- feat(lens): move traces and setup into Lens by @moe-berri in https://github.com/BerriAI/litellm/pull/44068
- test(proxy-extras): run the db push timeout hint test without a database URL by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44073
- fix(proxy-extras): build the SpendLogs indexes in the migration job instead of in migrations by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43948
- fix(mcp): resolve team-granted toolsets for non-admin keys and dashboard sessions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43908
- fix(bedrock): accept Converse messages with no content key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43936
- feat: add litellm.agent() to run claude code, codex, opencode and deep agents through the ai gateway by @ishaan-berri
  in https://github.com/BerriAI/litellm/pull/43885
- feat(ui): add test trace, tracing key and otel endpoints to tracing setup by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/44090
- feat(proxy): add LITELLM_DISABLE_LAZY_ROUTES to register optional routers at startup by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43911
- test(e2e): keep 1ms-timeout deployments off the provider cache by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44082
- refactor(repositories): daily activity repository with centralized bounded usage queries by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43398
- fix(bedrock): add beta for mid-conversation tool changes by @shrey-berri in
  https://github.com/BerriAI/litellm/pull/43833
- feat(proxy): bounded daily activity routes (aggregated, search, model_top_keys, export, cache_leakage_keys) for all
  usage entities by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43408
- feat(ui): usage pages consume bounded daily activity routes instead of storing all keys client-side by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43409
- build(docker): drop the no-op PROXY_EXTRAS_SOURCE switch from the non-root image by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44097
- fix(proxy): persist SSO display name as user_alias on login by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44065
- fix(cost-map): restore later azure Models API retirement dates and date gpt-6.1-sol by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44072
- feat(lens): simplify setup and investigation workflow by @moe-berri in https://github.com/BerriAI/litellm/pull/44089
- chore(cost-map): sync openrouter prices from the models API by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/44105
- fix(providers): keep thinking display updates beta by @shrey-berri in https://github.com/BerriAI/litellm/pull/43969
- feat(rust): embed migration folders with a shared migrate! macro by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44104
- refactor(tracing): normalize agent spans in Rust by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/44071
- perf(traces): recalculate ClickHouse TTL info only on retention changes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44117
- fix(proxy-extras): bound the lock waits of the partitioned SpendLogs index build by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44109
- build(deps): bump oauthlib to 4.0.0 to clear osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43899
- fix(ui): label lens trace services as agents by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44116
- fix(ui): split the KeyActivityPanel condition chains to bring the lint budget back under its ceiling by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44114
- chore: bump litellm-enterprise 0.1.72 -> 0.1.73, litellm-proxy-extras 0.4.103 -> 0.4.104 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44126
- feat(mcp): add Microsoft 365 (Graph) server to the MCP catalog by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43099
- chore(cost-map): add azure_ai deprecation dates from the Azure retired models page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44142
- fix(daily_activity): keep NULL entity ids when excluding entity ids by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44139
- fix(proxy): reject non-canonical daily activity dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44143
- fix(proxy): always exit when database setup fails at boot by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44141
- feat(tracing): add scoped SQL queries and schema-aware help by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/44085
- fix(guardrails): straiker v3 routes sk_agt_ keys to v3 and fails closed on a missing verdict by @PhimmStraiker in
  https://github.com/BerriAI/litellm/pull/44011
- test(integration): move legacy proxy, router and Redis tests into tests/integration by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44128
- chore(cost-map): take azure_ai claude-sonnet-4-5 retirement date from the Azure schedule by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44145
- fix(azure_storage): keep client call ids from sharing one Data Lake file by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44099
- fix(guardrails): restore Azure guardrail get_user_prompt dispatch and allow logging by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44067
- fix(proxy): keep tool payloads and logprobs unmasked in stored spend logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44075
- test(e2e): move live-provider legacy tests into tests/e2e by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44120
- chore(harness): remove banner comments, restating comments and dead in_loop_thread by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44161
- test(straiker): assert a saved api_version v1 with an sk_agt_ key routes to v3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44153
- refactor(types): replace Any with proven types in 7 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43844
- chore(release): backport #44066 to rc/1.105.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44215
- fix(proxy-extras): backport #44203 to rc/1.105.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44220
- fix(ui): leave unset callback select params out of the save payload (backport #44213 to rc/1.105.0) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44223
- chore: bump litellm-proxy-extras 0.4.104 -> 0.4.105 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44235
- fix(ui): shrink the sidebar logo so it stops outweighing page titles (backport #44247 to rc/1.105.0) by @yuneng-berri
  in https://github.com/BerriAI/litellm/pull/44251
- test: repair stale and polluting tests red on scheduled main CI (#44229) [rc/1.105.0] by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44254
- test(integration): opt the config pass-through spend-log case into auth (rc/1.105.0 backport of #44265) by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/44269
- test: fix three order-dependent and timing-flaky tests (rc/1.105.0 backport of #44271) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44281
- fix(proxy-extras): retry P3009 when a peer already recovered the named migration row (rc/1.105.0 backport of #44283)
  by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44308
- fix(bedrock): backport #44307 to rc/1.105.0 by @mateo-berri in https://github.com/BerriAI/litellm/pull/44317
- fix(otel): tolerate non-dict callback_settings.otel and ignore bare EXCLUDED_SERVICES env (backport #44086 to
  rc/1.105.0) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44241
- chore(ui): rebuild the Admin UI bundle on rc/1.105.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44386
- chore(deps): refresh locked dependencies on rc/1.105.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44803
- chore(docker): bump pgbouncer to 1.26.0 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45013
- feat(decisions): backport /v1/systemone, OpenAI-format /v1/decisions and the openai Decisions provider to rc/1.105.0
  (#44236, #45184, #45214) by @mateo-berri in https://github.com/BerriAI/litellm/pull/45189
- feat(guardrails): backport the decision model guardrail to rc/1.105.0 (#45663) by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/45894
- feat(decisions): backport the decisions and Jev follow-ups to rc/1.105.0 without the playground by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45905
- feat(ui): backport decision auto-router setup to 1.105 by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/45915
- chore: rebuild Admin UI bundle for rc/1.105.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/45927

## New Contributors

- @daqiangganjun made their first contribution in https://github.com/BerriAI/litellm/pull/38172
- @4refael made their first contribution in https://github.com/BerriAI/litellm/pull/41826
- @shrey-berri made their first contribution in https://github.com/BerriAI/litellm/pull/43221
- @agustin18 made their first contribution in https://github.com/BerriAI/litellm/pull/43319
- @shoemoney made their first contribution in https://github.com/BerriAI/litellm/pull/38049
- @YaseenBashaT made their first contribution in https://github.com/BerriAI/litellm/pull/43197
- @stewartpark made their first contribution in https://github.com/BerriAI/litellm/pull/43147
- @hsm207 made their first contribution in https://github.com/BerriAI/litellm/pull/43536
- @DeviaVir made their first contribution in https://github.com/BerriAI/litellm/pull/43558
- @Flexomatic81 made their first contribution in https://github.com/BerriAI/litellm/pull/43588
- @fedaeho made their first contribution in https://github.com/BerriAI/litellm/pull/43512
- @galovics made their first contribution in https://github.com/BerriAI/litellm/pull/42949

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.104.0...v1.105.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.104.2
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.104.2/cosign.pub \
  ghcr.io/berriai/litellm:v1.104.2
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- feat(decisions): backport /v1/systemone, OpenAI-format /v1/decisions and the OpenAI Decisions provider to
  stable/1.104.x for v1.104.2 (#44236, #45184, #45214) by @mateo-berri in https://github.com/BerriAI/litellm/pull/45190

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.104.1...v1.104.2

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.104.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.104.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.104.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- build(deps): re-suppress GHSA-h7x2-h6g9-p789 in osv-scan, mlflow still has no fixed release by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41036
- feat(auth): add breached password detection to password policy by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/39321
- feat(auth): add self-service password change and plug plaintext password leaks by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/39562
- feat(auth): force password reset for breached or admin-set passwords by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/40107
- perf(proxy): serialize /model/info listing once with orjson by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41061
- fix(utils): stop wrapper_async submitting the sync success handler twice by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41058
- test(integration): native responses and messages cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42010
- fix(proxy): stop re-sending un-resendable spend batches from the Redis buffer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41994
- fix(router): skip cooldown for background response cost poll 404s by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42046
- fix(router): stamp model_group when retrieving a batch, so batch tokens are attributable (internal copy of #38499) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42062
- test(mcp): restore scoped execution and credential isolation regressions by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42050
- feat(proxy)!: refuse to start with an unset, empty, or publicly known master key by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42019
- docs: stop advertising sk-1234 as the master key in shipped configs and examples by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42011
- test(logging): add autorouter estimate keys to the GCS pub/sub spend-log golden by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42061
- fix(router): add NotFoundErrorRetries so a retry policy can pin 404 retries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42045
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42077
- fix(google_genai): forward response schema and tool parameters through the generateContent adapter by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42067
- test(e2e): restore MCP OAuth happy-path coverage (LIT-3467) by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42051
- fix(mcp): tools/call no longer 404s on a worker that has not served tools/list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42072
- chore(prices): sync OpenRouter prices: 7 models, 6 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42082
- fix(proxy): wait for the spend-log table before creating startup views by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41974
- fix(guardrails): scan each choice's tool-call arguments apart on n>1 streams and log why a rewrite was discarded by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40986
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42089
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42092
- chore: remove the dead telemetry flag from the SDK, proxy CLI and configs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42071
- docs(tests): define the tier contract for unit, integration and e2e by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42099
- fix(proxy): coordinate v2 migration startup and qualify container recovery by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40932
- ci(tests): wire tests/unit into CircleCI and keep draining GHA shards green by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42103
- test(unit): block external sockets at import time and add a socket policy regression test by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42113
- fix(ci): excuse retired test-quality rules in the budget ratchet by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42116
- test: migrate wave 1 phase 2 legacy unit tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42108
- test(llms): migrate bedrock, baseten and base_llm batch tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42110
- test(llms): migrate phase 6 provider unit tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42107
- test: migrate nvidia, oci, ocr, oobabooga and openai legacy tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42115
- test: migrate phase 9 legacy llm provider tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42117
- test(llms): migrate phase 7 provider unit tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42114
- test: migrate wave 1 phase 8 legacy llm tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42112
- test(llms): migrate phase 5 provider unit tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42109
- refactor(types): replace Any with proven types in 30 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42127
- test(unit): make every tests/unit directory a package so pytest collection is unique by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42135
- test(unit): migrate wave 1 phase 3 anthropic, apiserpent, azure and azure_ai legacy tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42118
- test: migrate openai, openai_like and openrouter legacy tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42128
- test: migrate phase 14 wave 2 provider tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42132
- test: migrate phase 16 legacy tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42131
- test: migrate wave 1 phase 1 legacy tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42123
- test: migrate phase 12 legacy llm provider tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42137
- test: migrate phase 15 legacy tests to tests/unit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42136
- fix(proxy): enforce virtual key budgets for JEV test routing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41879
- feat(fal_ai): add Seedance 2.5 / 2.0 video generation via fal queue API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41980
- chore(prices): sync OpenRouter prices: 11 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42096
- test: migrate legacy provider tests to tests/unit (wave 2, phase 13) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42145
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42154
- chore(prices): sync OpenRouter prices: 5 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42155
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42157
- fix(auth): reject deactivated JWT users and refresh cached status by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42064
- fix(mcp): explain missing public client dependencies by @joshua-berri in https://github.com/BerriAI/litellm/pull/42148
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42162
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42163
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42164
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42166
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42168
- refactor(rust): split token counter backends by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42165
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42169
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42175
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42178
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42179
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42182
- feat(rust): add typed secret managers and shared auth adapters by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42173
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42184
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42187
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42192
- fix(responses): forward safety_identifier through the chat completion bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42193
- refactor(types): replace Any with proven types in 32 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42220
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42227
- fix(helm): render a fixed replicaCount on componentized deployments when HPA is disabled by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42207
- fix(proxy): return 422 instead of 429 for BudgetExceededError by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42097
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42234
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42240
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42243
- fix(a2a): send message/stream for Bedrock AgentCore streaming requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42239
- fix(registry): add MAI-Image-2.5-Pro pricing, fix Fireworks/Together entries, absorb verified open registry PRs, add
  Groq deprecation and Bedrock regional Qwen3 Next pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/34941
- fix(anthropic): forward safeguards and anthropic-beta unchanged on native /v1/messages by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42152
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42246
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42251
- chore(prices): sync Azure prices: 1 model, 1 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42249
- chore(prices): sync AWS Bedrock prices: 25 models [enrichment failed: AWS Bedrock, 66 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42250
- test(a2a): migrate a2a_protocol legacy tests to tests/unit (wave 3 phase 17) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42160
- feat(proxy): default to the v2 migration resolver by @yuneng-berri in https://github.com/BerriAI/litellm/pull/42105
- feat(auto-router): configure heuristic v2 success threshold by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42252
- chore(prices): sync Together AI prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42258
- chore(prices): sync OpenRouter prices: 6 models, 1 new by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42253
- fix(key_generate): use the user's own budget as the ceiling for UI session personal keys by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41588
- feat(team): show whether a member follows the team default budget and allow resetting to it by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41906
- chore(prices): sync AWS Bedrock prices: 13 models, 1 new [1 with gaps, enrichment failed: AWS Bedrock, 38 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42254
- chore(prices): sync OpenRouter prices: 7 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42261
- feat(proxy): add GET /utils/model_info to look up cost map info for unregistered models by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42121
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42265
- feat(xai): add grok-4.7 to the cost map by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42264
- ci(e2e): fix the stage-mirror batch reds and keep a redacted pytest log by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42143
- chore(prices): sync AWS Bedrock prices: 3 models [enrichment failed: AWS Bedrock, 32 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42269
- chore(prices): sync OpenRouter prices: 6 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42270
- feat(fal_ai): add gpt-image-2.5 flare/sunburst, flux/dev and image edits by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42095
- feat(bedrock): add us.moonshotai.kimi-k3 pricing and fill the global Kimi K3 entry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42271
- test(google): boot the unified Google proxy fixture with a real master key by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42120
- feat(auto-router): add JEV classifier alongside LLM classifier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41886
- fix(proxy): park requeued spend logs in Redis so they survive a pod restart during a DB outage by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42022
- fix(bedrock): forward anthropic-beta headers verbatim on the Claude platform messages path by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42275
- chore(prices): sync AWS Bedrock prices: 4 models [enrichment failed: AWS Bedrock, 26 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42279
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42280
- fix(azure_ai): bridge gpt-5.4+ function tools with reasoning to the Foundry Responses API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42041
- fix: apply configured cache_control_injection_points beside client cache_control marks by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41956
- fix(token_counter): count replayed redacted_thinking blocks so prompt_caching keeps pinning by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42069
- fix(mcp): paginate prompt and resource discovery by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39189
- chore(prices): sync AWS Bedrock prices: 3 models [enrichment failed: AWS Bedrock, 18 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42290
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42289
- fix(router): keep prompt caching affinity when the breakpoint moves by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42080
- feat(ui): show prompt caching requests and net savings by @tin-berri in https://github.com/BerriAI/litellm/pull/42055
- feat(bedrock_mantle): serve /v1/messages for Claude models on Mantle's native Anthropic Messages API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42049
- feat(policy_engine): add default fallback policy attachments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42119
- fix(mcp): handle split UTF-8 routing previews by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/34919
- fix(bedrock): send s3BucketOwner on batch input and output data config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42262
- feat(rust): scaffold cache foundation for Python parity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42196
- fix(fal_ai): price images from the dimensions fal returns by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42282
- chore(prices): sync AWS Bedrock prices: 1 model [enrichment failed: AWS Bedrock, 16 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42298
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42297
- feat(fal_ai): add MiniMax H3 text-to-video and reference-to-video by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42286
- fix(ci): let the install smoke test boot its key-less proxy config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42296
- fix: rename the mainland China brand to Qianwen AI Platform by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42284
- test(integration): endpoint, breakdown component and failure support in the cost harness by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41999
- test(integration): embeddings, rerank, completions and moderations cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42020
- chore(prices): sync OpenRouter prices: 4 models, 3 new by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42305
- test(integration): audio, image and per-unit cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42024
- feat(ui): add upgrade banner with latest release changelog stats by @kerry-berri in
  https://github.com/BerriAI/litellm/pull/40429
- fix(fal_ai): surface fal errors in video status and content instead of completed and generic 500 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42306
- test(integration): passthrough route cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42028
- fix(proxy): detach stored credential when model editor selects None by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42291
- fix(proxy): renew budget reservation counter TTL while the request is in flight by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40322
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42320
- test(integration): pricing dimension and provider reported cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42035
- fix(anthropic): forward Claude Code safeguards and dangerous-tool-use beta to Bedrock Invoke and Vertex on
  /v1/messages by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42288
- feat(edenai): add Eden AI provider across chat, Responses, Messages, embeddings, audio, images and video by @hMED22 in
  https://github.com/BerriAI/litellm/pull/41101
- feat(rust-cache): serve RedisClusterCache natively as a Redis topology by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42317
- test(integration): provider wire cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42052
- test(e2e): replace custom endpoints_client with provider SDK clients by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/34358
- fix(mcp): keep oauth scopes in admin api credential redaction by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39805
- fix(otel v2): map OCR page markdown onto the generation output by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42267
- test(integration): proxy behaviour cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42060
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42333
- test(integration): batch and realtime cost cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42066
- fix(proxy): keep config-defined deployments when a config read returns no model_list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41505
- feat(rust): add CyberArk Conjur secret manager backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42303
- fix(rust): preserve Python settings semantics at the native boundary by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42300
- fix(alerting): deliver every distinct alert queued in one flush window by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42314
- fix(bedrock): keep batch S3 credentials out of chat requests and debug logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42312
- fix(proxy): evict the cached user row when SCIM or /user/delete removes a user by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42315
- fix(auth): fail closed when the team membership lookup hits a db outage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42036
- test(migrations): cover the release-to-release upgrade path by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42294
- feat(rust): add Azure Key Vault secret manager backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42309
- feat(rust): native Azure Blob response cache backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42321
- chore(prices): sync AWS Bedrock prices: 6 models [enrichment failed: AWS Bedrock, 4 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42338
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42337
- refactor(types): remove 1,173 Any errors across 169 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/40251
- fix(responses): stream one lifecycle across MCP auto-execute rounds by @Atharva-Kanherkar in
  https://github.com/BerriAI/litellm/pull/40121
- fix(responses): stop agentic follow-up from passing request params twice by @chopratejas in
  https://github.com/BerriAI/litellm/pull/41560
- fix(streaming): keep an explicit provider prompt_tokens=0 or completion_tokens=0 in streamed usage by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42323
- fix(router): walk every entry of a fallback list after a mid-stream failure by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42283
- refactor(mcp): extract explicit operation context and dispatch by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42292
- test: fix stale budget-status and bad-database-url assertions by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42339
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42349
- fix(responses): patch custom_tool_call_output in place on guardrail write-back by @chopratejas in
  https://github.com/BerriAI/litellm/pull/41561
- feat(rust): add native disk cache backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42311
- feat(auth): breached password detection, self-service change-password and forced password reset by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42278
- feat(docker): add a quickstart compose file served from the product repo by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42326
- fix(xai): accept max_completion_tokens as a supported param by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42353
- feat(rust): add native GCS object-store cache backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42325
- feat(rust): add HashiCorp Vault secret manager crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42308
- fix(proxy): apply DB-stored callback redaction settings before logger init by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42122
- fix(mcp): keep server lists stable across refreshes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41074
- chore(prices): sync OpenRouter prices: 4 models, 3 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42357
- feat(rust): add native S3 cache backend by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42313
- feat(xiaomi_mimo): add mimo-v2.6-pro and mimo-v2.6-flash cost map rows with live e2e coverage by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42362
- fix(bedrock): add bare moonshotai.kimi-k3 cost map entry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42363
- feat(cache): add native Valkey semantic cache backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42316
- fix(logging_worker): make flush() survive an event loop change by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42355
- fix(auth): let jwt team_allowed_routes paths grant auth=true passthrough by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42346
- fix(rust): declare _CacheTestHandle.valkey_semantic in native stub by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42364
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42365
- feat(ui): add internal-user savings and auto-router usage by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42026
- test(model_management): cover actor edges and wildcard models by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41769
- feat(ui): expose remaining complexity router advanced settings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42293
- test(ui): cover dashboard form journeys by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41773
- test(router): cover legacy lowest TPM selection by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41795
- feat(proxy): report the source of alerting, UI and router settings on read by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41788
- fix(proxy): record aborted outcome when spend-log cleanup is cancelled at shutdown by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/41213
- fix(router): make context-window escalation opt-in by @tin-berri in https://github.com/BerriAI/litellm/pull/41872
- feat(cache): serve Redis Semantic caches natively in Rust by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42319
- fix(cli): preserve newer installed status lines during setup by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42356
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42371
- feat(agents): attach access groups to agents and enforce them for models, MCP servers and agent calls by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41634
- fix(guardrails): run key-attached guardrails on /v1/videos by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42354
- fix(azure): propagate asyncio.CancelledError instead of raising a 500 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42295
- test(e2e): cover chat and responses registry gaps by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41794
- feat(cache): serve QdrantSemanticCache natively from Rust by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42324
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42377
- feat(ui): show Capability and FUSE v2 routing forecasts by @tin-berri in https://github.com/BerriAI/litellm/pull/42057
- fix(cache): keep native Redis semantic binding and Qdrant batch writes after merge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42379
- feat(ui): add per-user breakdown to team usage export by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42367
- feat(jwt-key-mapping): accept token_id as an alternative to the plaintext key by @Louis-Vauterin in
  https://github.com/BerriAI/litellm/pull/39578
- fix(openrouter): remove the retired stealth/union-alpha model from the cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42386
- feat(pricing): add xai grok-4.20 aliases and image token prices from /v1/language-models by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42384
- test(proxy): isolate the agent read-through singleton between unknown-agent tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42389
- fix(mcp): return camelCase tool keys from /v1/mcp/tools after the SDK 2 upgrade by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42352
- fix(logging): price terminal Responses stream events from their inner response by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42385
- fix(bedrock): send every Mantle beta in the anthropic-beta header on the bedrock/mantle route by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42376
- fix(bedrock): sign batch S3 requests with s3_access_key_id and s3_secret_access_key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42342
- feat(fal_ai): add flux-lora-depth image edits and moondream3 chat completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42334
- feat(proxy): opt-in litellm_call_id in JSON error bodies by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42391
- fix(fal_ai): price non-canonical image sizes from the nearest row and honour dump options by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42336
- fix(proxy): drop cost-map metadata echoed back on model save by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41944
- feat(openrouter): price typesafe/jev-1.13 and add an openrouter decisions pass-through by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42301
- feat(cost): warn and count $0 cost on billable requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42345
- fix(proxy): release unclaimed budget reservations at request end by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42304
- test(integration): move Xiaomi MiMo coverage from live e2e to the providers wire shard by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42395
- feat(fal_ai): add queue-only /fal_ai pass-through route with spend tracking by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42360
- fix(auth): fail closed when the JWT single-team fallback or compact editor membership read hits a DB outage by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42344
- refactor(agentic-loop): build follow-up kwargs in one place so no executor can repeat a request param by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/42307
- fix(responses): drop client_metadata and merge system messages for Databricks chat-only models by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42390
- test(e2e-ui): check the MCP Tools tab against the upstream's own tools/list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42397
- test(integration): chain a proxy-issued previous_response_id in the cost suite by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42396
- feat(rust-bridge): add cache and secret migration foundations by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42328
- fix(proxy): surface a database outage from the user read as 503 no_db_connection by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42399
- test(pricing): assert cache-priced vertex grok rows advertise supports_prompt_caching by @kumarpriyanshu09 in
  https://github.com/BerriAI/litellm/pull/41526
- fix(bedrock): price bedrock/mantle/<model> deployments from the base model row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42402
- fix(anthropic_adapter): keep reasoning_effort a string for targets that stay on chat completions by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42401
- chore(prices): sync OpenRouter prices: 2 models, 2 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42381
- feat(proxy): add TinyFish Agent API passthrough with per-step billing by @Zechereh in
  https://github.com/BerriAI/litellm/pull/41099
- chore(prices): sync OpenRouter prices: 2 models, 2 new by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42407
- ci: skip cost map file checks on PRs that leave the cost map untouched by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42406
- feat(tokenizer): preserve Python defaults with opt-in Rust dispatch by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42174
- fix(presidio): mask PII in streaming /v1/messages output by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42351
- fix(otel v2): map completions, images, speech, transcription and moderation output onto the Langfuse generation output
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42394
- fix(cost): honor per-second custom pricing on chat completions for every provider by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42403
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42418
- feat(errors): prefilled GitHub issue link on unmapped internal errors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42065
- test(e2e): add conversational matrix across chat, messages and responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42359
- fix(proxy): answer 503 no_db_connection on management routes when the caller's user read hits a database outage by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42410
- fix(e2e-stack): print add-mask lines only under GitHub Actions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42423
- feat(errors): add stream and safe config flags to the bug report link by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/42428
- feat(router): native compact-to-fit across conversation APIs by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42074
- fix(mcp): keep config-defined servers read-only by @joshua-berri in https://github.com/BerriAI/litellm/pull/42299
- ci(code-quality): allowlist _render_json in the recursive detector by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42442
- fix(guardrails): store the masked output in spend logs when Presidio masks the response by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42441
- fix(jwt): accept a team alias in x-litellm-team-id by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42445
- chore(prices): sync OpenRouter prices: 14 models, 1 deprecated [enrichment failed: OpenRouter, 5 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42438
- feat(rust): align secret manager operation contexts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42480
- chore(prices): sync OpenRouter prices: 1 model [enrichment failed: OpenRouter, 5 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42485
- feat(arize): per-team success and error sampling rates for the Arize AX callback by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42383
- test(unit): make bedrock collector and secret scan timing tests deterministic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42405
- feat(anthropic): add Claude Opus 5.5 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42489
- fix(gemini): simplify model version check by @philschmid in https://github.com/BerriAI/litellm/pull/42465
- fix(bedrock/claude_platform): strip body params the AWS endpoint rejects by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/31203
- fix(proxy): never render credential-bearing config keys in the bug report by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42493
- fix(cost): bill batch prompts above 272K at OpenAI's long-context batch tier by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39861
- fix(otel v2): map rerank and search output and the OCR, image edit and search input onto the Langfuse generation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42444
- test(response_metadata): make the detailed-timing receive-anchor test timezone independent by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42429
- fix(utils): stop a nested additional_drop_params entry from crashing openai-compatible calls by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42492
- fix(jwt): say x-litellm-team-id matched no team id or alias in the 403 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42495
- fix(ui): surface the owner's user budget on keys without their own budget by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38220
- test(proxy): give every ui settings endpoint test a fresh settings store by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42430
- chore(prices): sync Azure prices: 34 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42502
- chore(prices): sync OpenAI prices: 25 models [enrichment failed: OpenAI, 32 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42501
- feat(router): time-windowed team reservation of deployments via model_info.access_windows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42398
- feat(terraform): expose server_metadata on litellm_key so undeclared metadata is visible by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42453
- fix(mcp): restore legacy SSE and bounded cancellation cleanup by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42382
- chore(prices): sync Google Gemini prices: 13 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42500
- fix(realtime): surface an upstream handshake refusal as an error event and policy close by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42388
- feat(openai): add GPT-6 Sol and GPT-6 Luna by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42515
- fix(router): explain fallback outcome in plain words in the raised error by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42509
- fix(cost): honor deployment pricing for image generation by @patel-26meet in
  https://github.com/BerriAI/litellm/pull/39311
- fix(streaming): let a later usage event zero out stale cache counts (#40736) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42330
- fix(fal_ai): handle seconds=auto and oversized sizes for minimax h3 videos by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42504
- fix(proxy): write key deleted audit logs for cascade and alias key deletions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42446
- fix(rust_bridge): keep Messages, token counter and tokenizer routes on Python by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42517
- chore(pricing): remove retired models flagged by the provider sync by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42521
- feat(proxy): admin-only /debug/report sharing the bug report environment by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42440
- fix(aws_secret_manager_v2): restore secret scheduled for deletion instead of failing CreateSecret by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42454
- feat(rust): add python-compat crate for Python data formats by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42510
- fix(langsmith): json.dumps with default=str so non-serializable metadata does not crash batch flush by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42424
- fix(proxy): make the lazy OpenAPI snapshot byte-identical on every Python version by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42519
- test(rust_bridge): drop route dispatch assertions, test the bridge directly by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42536
- fix(websearch_interception): keep intercepted searches under the parent request's session and trace by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41711
- test(e2e): assert a cooldown reaches a sibling replica within the 1s Redis read interval by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42422
- feat(proxy): opt-in include_guardrail_response returns guardrail_information in the response by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42327
- feat(logs): add span type filter to request logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42491
- fix(e2e): route credential, cost map, and UI login calls to the control plane by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42506
- test(google_genai): move unified_google_tests to gemini-3.5-flash-lite by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42520
- feat(router): add group-scoped priority routing strategy by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42378
- fix(fal_ai): align /fal_ai queue gate with the pricer and normalise resolution type by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42505
- fix(fal_ai): reuse the status client and headers on the video result probe by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42511
- refactor(rust): align the cache crates with Python and wire every native backend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42530
- fix(fal_ai): honour global api_base for image generation and reject non-string reasoning_effort with 400 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42512
- fix(ui): rename reminder markers to Ignore Custom Tags by @tin-berri in https://github.com/BerriAI/litellm/pull/42370
- chore(prices): sync Baseten prices: 12 models, 9 new [enrichment failed: Baseten, 15 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42558
- fix: enforce disable_custom_api_keys from general_settings by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42437
- feat: add configurable provider affinity header mapping by @togear in https://github.com/BerriAI/litellm/pull/41033
- fix(proxy): share model rate-limit buckets between a model_group_alias and its target by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42516
- test(e2e): one request lands the same spend on every surface by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42540
- fix(mcp): apply post-call rewrites without stale structured output by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41530
- chore(prices): sync Baseten prices: 4 models, 4 new [enrichment failed: Baseten, 3 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42578
- fix(otel): honor SSL_CERT_FILE and ssl_verify in OTLP HTTP exporters by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42106
- chore(prices): sync OpenAI prices: 3 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42557
- fix(ssrf): point the blocked-address remediation at litellm_settings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42508
- fix(model_prices): registry audit 2026-09-22, absorb open pricing PRs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42543
- fix(gateway): expose /api/event_logging/batch on the gateway allowlist by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42572
- fix(proxy): honor DATABASE_DISABLE_PREPARED_STATEMENTS in the litellm CLI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42556
- chore(prices): sync Vertex AI prices: 20 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42577
- fix(proxy): attribute provider and model_info on pre_call_hook rejections by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41077
- chore(cost-map): remove models past their deprecation date by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42435
- test(vcr): guard leaked cassette patches and make injected-transport embedding tests immune by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42542
- fix(otel): keep text completion choice fields beside the synthesized message by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42537
- fix(mcp): preserve discovery attribution and sanitize logging headers by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42541
- fix(proxy_cli): import proxy_server once on script-style boot by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42584
- feat(bedrock): add Claude Opus 5.5 pricing and capabilities by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42588
- test(e2e): hold every worker under an idle RSS budget before any traffic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42552
- feat(cost-map): add Claude Opus 5.5 for Vertex AI and Azure AI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42599
- feat(proxy): configurable key_alias_pattern for key generate, update, and regenerate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42553
- test(proxy): make two proxy-infra tests independent of sibling-test state by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42581
- test: count a zombie grandchild as gone in the migrate deploy timeout test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42570
- test(e2e): run the memory cell alone on the shared stack by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42518
- fix(caching): keep embedding cache hits aligned with request inputs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42571
- chore(prices): sync xAI prices: 3 models, 3 new [3 with gaps] by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42591
- fix(otel): record the GenAI exception event through the Logs API on both OpenTelemetry lines by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42431
- fix(spend): return 400 from /spend/calculate for a model with no pricing row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42497
- fix(anthropic): return 400 instead of 500 when a content list holds a bare string by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42420
- feat(rust): add standalone cost calculator by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42604
- feat(logging): add normalized_error cluster key to error_information by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41715
- test(bedrock): point unit tests at model ids still in the cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42606
- feat(rust): add immutable model catalog crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42605
- fix(ui): let the Create Key user picker find users by user_id, not just email by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41687
- test(cost_calculator): point image-generation deployment price test at a live gemini row by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42615
- test(utils): accept the per-size image cost keys in the price-map schema check by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42612
- fix(ollama): send PNG and JPEG images without requiring Pillow. by @Pawan-Shahane in
  https://github.com/BerriAI/litellm/pull/41979
- fix: answer get_api_base for github_copilot and chatgpt without running the login flow by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42602
- test: point CircleCI-only suites at models still in the cost map by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42617
- fix: drop duplicate cache_read_input_token_cost_batches keys from the price maps by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42623
- fix(s3): replace colons in generated log filenames by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/40452
- test(realtime): drop legacy InvalidStatusCode tests and pin websockets imports by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42624
- fix(bedrock): treat blank AWS_S3_* env vars as unset for batch jobs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42528
- ci(test-unit): drop dead misc shard paths and skip missing paths with a warning by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42603
- fix(proxy): keep the in-flight daily spend batch when shutdown cancels the flush by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42593
- fix(utils): isolate callback errors in async_post_call_success_deployment_hook by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42535
- test(e2e): add secret manager lanes for HashiCorp Vault and CyberArk Conjur by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/42503
- feat(ui): simplify auto-router setup and clarify feature limits by @moe-berri in
  https://github.com/BerriAI/litellm/pull/42625
- feat(ui): add native LiteAdmin assistant by @tin-berri in https://github.com/BerriAI/litellm/pull/42443
- fix(mcp): preserve credential authority in DCR bridge authentication by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42563
- feat(ci): close open pull requests superseded by a merged fix on their linked issue by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42609
- test(cost): repoint the Azure image cost test at gpt-image-2 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42631
- feat(logger): dispatch Python logging through the Rust diagnostics processor by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42616
- fix(bedrock): drop unsupported sampling params on converse reasoning models by @emerzon in
  https://github.com/BerriAI/litellm/pull/39834
- test(utils): raise the post-success hook error from a guardrail in the failure-hook regression by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42646
- chore(docker): bump wolfi-base digest to pick up glibc 2.44-r6 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42643
- chore: bump litellm-enterprise 0.1.69 -> 0.1.70, litellm-proxy-extras 0.4.100 -> 0.4.101, litellm 1.103.0 -> 1.104.0
  by @yuneng-berri in https://github.com/BerriAI/litellm/pull/42633
- fix: repair seven regressions caught by CircleCI on main by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42640
- chore(e2e): move the compat-matrix populator from a GCE VM to a Render cron job by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42608
- chore(prices): sync Google Gemini prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42642
- chore(prices): sync OpenAI prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42648
- fix(bedrock): stream /v1/messages Invoke bytes through instead of holding them in a 1024-byte chunker by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42607
- fix(bedrock): send json_schema as a forced tool on Claude Opus 4.7 and 4.8 Converse by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42644
- test(e2e): tolerate provider-side flakes on five full-suite cells by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42628
- chore(prices): sync AWS Bedrock prices and sources from the AWS price list by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/42632
- fix(pricing): drop the unpublished cached rate from the Gemini Live preview entries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42651
- test(integration): regression tests for August provider translation and streaming bugs by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42621
- fix(vector_stores): keep config-defined vector stores listed and read-only by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42574
- test(integration): regression tests for August cost tracking and budgeting bugs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42622
- chore(prices): sync Vertex AI prices: 2 models, 2 new [enrichment failed: Vertex AI, 224 held] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42589
- fix(pricing): align bedrock_mantle/openai.gpt-daybreak-blue-5.6-sol with its Bedrock model card by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42672
- chore(prices): sync AWS Bedrock prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42673
- chore(prices): sync AWS Bedrock prices: 11 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42677
- fix(prices): align regional Bedrock Mistral Large 24.02 keys with the AWS pricing page by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42684
- chore(prices): sync AWS Bedrock prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42685
- test(integration): allow skipped nodes and drop the shard cap by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42687
- chore(prices): sync Vertex AI prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42680
- fix(policy_engine): keep inherited parent guardrails when a child policy condition misses by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42548
- fix(proxy): publish auth cache invalidations in the background so a wedged coordination Redis cannot stall user
  updates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42534
- feat(otel): emit gen_ai.conversation.id from the caller's session id on v2 LLM spans by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42486
- ci: remove the unused create-release workflow by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42696
- fix(proxy): revoke UI session tokens on logout and password change by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/42463
- refactor(types): replace Any with proven types in 5 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42722
- chore(prices): sync OpenRouter prices: 19 models, 9 new [18 held] by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42592
- fix(model_prices): add azure_ai gpt-image-2 and groq llama-guard-3-8b deprecation dates by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42738
- fix(proxy): validate model credential name only when it changes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42701
- feat(models): add openrouter/aion-labs/aion-3.5-mini pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42743
- test(integration): add MCP gateway coverage wave 1 with a dedicated mcp shard and proxy coverage artifact by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42711
- fix(ui): keep untouched stored auto-router booleans and reminder marker casing on save by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42703
- feat(bedrock): add gpt-6-sol and gpt-6-luna model pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42746
- chore(ci): drop litellm_internal_staging and litellm_oss_staging references, main is the only trunk by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42745
- feat(cost-map): add Azure Foundry pricing for gpt-6-sol and gpt-6-luna by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42747
- feat(secrets): route secret resolution through native Rust backends by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42619
- test: deflake fuzzy picker, breached-password HIBP, and MCP stdio timeout tests (rolling deflake 2026-09-22) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42125
- feat(gemini): add gemini-3.8-flash-tts and gemini-3.8-flash-lite-tts prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42752
- test(integration): regression tests for July provider translation, routing and streaming bugs by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42693
- test(integration): regression tests for July cost tracking, budgeting and spend bugs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42694
- feat(models): add openrouter/stealth/space-bunny-alpha by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42759
- fix(params): stop stream_chunk_size reaching provider request bodies by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42664
- ci: add merge smoke checks workflow with loopback-only harness and 11 curated cases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42709
- fix(completion_extras): forward non-enum reasoning_effort through the Responses bridge instead of dropping it by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42452
- fix(bedrock): honour stream_chunk_size in Invoke streaming by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42686
- fix(prices): add baseten/zai-org/GLM-5.3-Fast pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42764
- fix(ui): keep per-user MCP credentials updatable and clearable after setup by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42652
- test(rust): model the blocking OCR hook as a guardrail so its raise propagates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42775
- feat(guardrails): straiker guardrail speaks the v3 platform API (/api/v3/detect) by @PhimmStraiker in
  https://github.com/BerriAI/litellm/pull/41880
- fix(anthropic): preserve MCP tool results in the non-Anthropic Messages bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42783
- test(integration): cover customer reported cache key, cache_control, bedrock request id, responses schema, scim and
  tag budget contracts by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42785
- chore(prices): sync OpenRouter prices: 2 models, 2 deprecated [20 held] by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42756
- ci: add tests-only CircleCI pipeline with coverage and docs validation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42773
- chore(prices): sync Baseten prices: 1 model by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42771
- feat(bedrock): add bare openai.gpt-6-sol and openai.gpt-6-luna cost map rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42798
- feat(cache): add a guarded native response-cache resolver foundation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42769
- feat(embeddings): add native dispatch foundation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42799
- fix(mcp): return 401 challenge for REST token-exchange tool calls without a subject token by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42782
- fix(mcp): forward caller bearer on REST oauth_delegate tool calls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42787
- feat(models): add together_ai/together/Tev1-4B-experimental by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42807
- chore(prices): sync Fireworks AI prices: 2 models, 2 new [2 with gaps] by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42590
- feat(rust-bridge): extend native dispatch foundation to chat completions, responses, and messages by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42805
- feat(bedrock): serve the OpenAI models on bedrock-runtime's native Responses API (internal copy of #38489) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42767
- fix(redis): authenticate sync clusters with IAM credential providers by @SiluPanda in
  https://github.com/BerriAI/litellm/pull/40204
- fix(proxy): apply user_api_key_cache_max_size to the key object partition by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42796
- fix(mcp): keep tool attribution on guardrail-blocked REST calls by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42790
- chore(prices): sync OpenRouter prices: 1 model [17 held] by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42806
- fix(key_management): invalidate cached object permissions on key update by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36719
- docs: simplify pull request template into plain English questions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42813
- test(straiker): deterministic integration audit of the v3 platform relay by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42781
- fix(otel): root post-response service spans in their own trace linked to the request by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42826
- revert: restore the full pull request template (reverts #42813) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42828
- fix(ui): hide LiteAdmin in Playground and add admin preference by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42755
- fix(ui): prefer native providers in auto-router presets by @tin-berri in https://github.com/BerriAI/litellm/pull/42639
- fix(shadow-eval): replay approved pre-call guardrail snapshots by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42774
- fix(ui): show ten prompt caching requests per page by @tin-berri in https://github.com/BerriAI/litellm/pull/42638
- feat(lint): add LIT013 flagging *-ok suppressions that suppress nothing and remove the 240 stale ones by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42793
- fix(mcp): reject duplicate MCP server names and aliases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42791
- feat(proxy): honor model_info.discoverable on the model listing endpoints by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42825
- feat(cost-map): add vertex ai llama 3.3 70b, veo 2/3, virtual try-on and 2.5 tts rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42837
- fix(proxy): gate disable_global_guardrails on keys and teams to proxy admins by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42699
- fix(models): sync openrouter prices from the models API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42832
- feat(models): add gemini preview aliases and deep research 04-2026 rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42833
- docs(pr-template): drop empty sections from the PR body and tighten the User Flow by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42794
- feat(ui): configure prompt caching request rows per page by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42842
- fix(ollama): read the JSON thinking field on non-streaming completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42838
- feat(models): add openai chat-latest, codex and deep-research rows from the model docs by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42834
- fix(proxy): document request body and response schemas for the Responses API in OpenAPI by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42802
- fix(models): add the June 1, 2026 retirement date to the vertex_ai gemini-2.0-flash rows by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42850
- fix(caching): stamp provider on sync cache-hit logs so responses spend logs record provider by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42830
- feat(models): add 39 together_ai chat rows priced by the Together models API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42851
- chore(models): add deprecation_date to claude-mythos-preview from the Anthropic deprecations page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42845
- test(integration): assert /v1/responses usage reports Anthropic system cache write then read by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42855
- fix(models): add the sora-2-pro shutdown date to the sora-2-pro-high-res rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42846
- feat(models): add openrouter/openai/gpt-oss-120b:batch from the OpenRouter models API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42847
- feat(models): add gemini lyria-realtime-exp row inherited from lyria-3.5 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42848
- feat(bedrock): add 17 aws-bedrock cost map rows from provider sync by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42852
- fix(models): add fireworks deprecation dates for kimi k2.6 fast, kimi k2.7 code fast and glm 5.2 fast us by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42849
- fix(model-catalog): declare above_32k cost fields on ModelInfo by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42856
- fix(model_prices): registry audit 2026-09-23, in-region Bedrock Claude prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42779
- test(integration): cover per key tag rpm limits and tag budget_duration resets by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42859
- fix(models): add fireworks deprecation date for glm 5.2 fast serverless rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42866
- chore(vertex_ai): add deprecation dates for retired claude 3 and jamba 1.5 partner models by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42867
- test(integration): assert /v1/models reports max_input_tokens and max_output_tokens by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42858
- fix(fireworks_ai): route firerouter short names and bill pass-through legs at the routed model's rates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42814
- fix(models): add azure gpt-4o-mini-transcribe and gpt-4o-mini-tts deprecation dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42873
- fix(models): add openai deprecation date for gpt-5-chat-latest and gpt-5-chat by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42872
- fix(models): add fireworks 2026-09-25 deprecation dates for glm 5.2, kimi k2.6, kimi k2.7 code, deepseek v4 and muse
  glimmer rows by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42874
- fix(model_prices): bedrock bare Claude ids priced at the Global SKU (aws-bedrock sync) by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42875
- feat(cost-map): add retired azure gpt-5 chat and o1-preview data zone rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42878
- fix(models): correct gemini robotics er 2 preview audio input price by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42877
- feat(vertex_ai): add gemini-3.8-flash-cyber pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42879
- fix(presidio): stream non-Anthropic raw SSE through the post_call hook unbuffered by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42777
- fix(cost-map): halve openrouter deepseek-v4-flash-0731 output price by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42881
- fix(cost-map): sync vertex-ai deprecation dates from Vertex model lifecycle pages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42882
- fix(cost-map): add azure gpt-realtime-mini deprecation date by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42883
- fix(models): correct fireworks kimi k3 us pricing to the published rate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42884
- fix(cost-map): add azure gpt-realtime-mini-2025-10-06 deprecation date by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42885
- fix(logging): scan the exceeded budget wording linearly so a crafted error message cannot stall the proxy by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42778
- fix(proxy): keep deployment labels on cache-hit post_call guardrail rejections by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42780
- fix(proxy): do not requeue a daily spend batch whose commit already left for postgres by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42786
- fix(cost-map): sync openrouter prices and add fireworks ember-1 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42889
- fix(cost-map): source and chat completions endpoint for bedrock mantle gpt-5.4 and gpt-5.5 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42890
- feat(cost-map): add vertex_ai/gemini-3.8-live by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42891
- fix(passthrough): log upstream 4xx/5xx error bodies and carry them into the failure hook by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/42695
- test(integration): add read-replica routing harness to the CircleCI integration suite by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42692
- fix(s3_v2): bound concurrent S3 uploads per flush and add opt-in JSONL batch files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41258
- fix(cost-map): source for bedrock mantle gpt-5.6 luna, sol, terra and grok-4.6 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42898
- test(integration): edge-case matrices for malformed token limits and callback_settings shapes by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42895
- fix(cost-map): add azure deprecation dates for gpt-6 and gpt-realtime-whisper by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42897
- feat(cost-map): add wandb DeepSeek-V4.1-Flash and gemma-4-26B-A4B-it by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42924
- fix(cost-map): update openrouter kimi-k2.7-code input price by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42932
- fix(cost-map): add azure deprecation dates for regional gpt-6 rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42933
- chore(techdebt): clear fresh tech debt from the last 24 hours (rolling, 2026-09-06 to 2026-09-24) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42710
- fix(cost-map): sync vertex-ai rows (gemma 4 maas cache price, chirp_2) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42942
- feat(bedrock): add gpt-5.4 and gpt-5.5 us and global inference profile pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42941
- fix(cost-map): update azure gpt-4.1-nano and gpt-4o-2024-05-13 retirement dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42947
- fix(proxy): list key and team model aliases in GET /v1/models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42908
- fix(cost-map): sync openrouter prices for deepseek v4 and glm-5.3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42952
- fix(cost-map): add batch prices for vertex gemini-3.8-flash-cyber by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42953
- fix(cost-map): add azure realtime, audio and partner model rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42954
- fix(cost-map): sync openrouter deepseek-v4-pro prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42956
- fix(cost-map): sync openrouter deepseek-v4-pro prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42964
- fix(proxy): fail parked DB lookups at a deadline and flip readiness while they stall by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42654
- fix(cost-map): sync openrouter deepseek-v4-pro prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42969
- feat(cost-map): sync azure models, add MAI-Image-2.6, deepseek-v4.1-flash, muse-spark-1.3 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42970
- fix(bedrock): extrapolate global cris pricing for gpt-5.4 and gpt-5.5 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42971
- fix(cost-map): sync openrouter deepseek v4 flash, v4 pro and v4.1 flash prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42974
- refactor(types): replace Any with proven types in 13 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42937
- fix(cost-map): sync openrouter deepseek-v4-pro prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42978
- fix(cost-map): add vertex ai priority audio input prices for gemini flash rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42980
- feat(rust_bridge): stamp x-litellm-rust on native sync and async streams at the bridge boundary by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42758
- feat(azure): add gpt-audio and gpt-realtime alias rows from the Azure model list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42981
- fix(cost-map): align openrouter deepseek-v4-pro cache hit price with cache read by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42985
- fix(cost-map): take the later azure deprecation date for gpt-4.1-nano, gpt-4o-transcribe and gpt-realtime-2.1 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42986
- fix(cost-map): add supports_reasoning to azure/eu/gpt-6-astra by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42989
- fix(mcp): reject origins outside the configured allowlist by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/42649
- fix(cost-map): drop stale cache_hit field from openrouter deepseek-v4-pro by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42994
- fix(cost-map): add vertex cache read, batch and above 200k prices for gemini image preview rows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42995
- test(ollama): assert the images sent to Ollama instead of echoing them through response by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42905
- fix(ui): pass is_proxy_admin for proxy admins on the models page team drill-in by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43003
- test(e2e/ui): give the logout specs their own admin session by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42930
- fix(azure): update gpt-audio-mini and gpt-5-chat deprecation dates from the retirement schedule by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43017
- test(vertex_ai): run the files peak-memory guards without coverage tracing by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42914
- test(mcp): stop a comprehension variable from shadowing the body() helper by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42906
- test(mcp): patch create_mcp_server_if_identifier_free in the store-model-in-db MCP tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42916
- test(guardrails): run the cache-hit redis outage test on the shared owned_redis helper by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42925
- feat(rust): shape Anthropic Messages requests natively by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42982
- fix(prometheus): add model_group label to deployment request and rate limit metrics by @ahamedshaik16 in
  https://github.com/BerriAI/litellm/pull/42966
- fix(cost-map): add the Vertex shutdown date to gemini-2.5-flash-native-audio by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43024
- feat(vertex): native batch JSONL passthrough with cost tracking by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42810
- fix(logging): pass provider response headers to callbacks on every endpoint by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42824
- feat(usage): search keys beyond the top-N usage subset by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42827
- feat(usage): search team keys beyond the top-N in the Team usage view by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42857
- fix(bedrock): route unmapped openai family model ids to converse by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42713
- refactor(rust): move tests.rs files inline or under tests/ and drop autotests = false by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43028
- fix(cost-map): add video and reasoning output prices to vertex gemini-omni-1.1-flash by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43036
- feat(proxy): server-side Team Usage export beyond the top-N key cap by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42996
- fix(proxy): stop leaking periodic tasks on every DB config reload by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42784
- chore(cost-map): add azure deprecation dates from the Models API for five realtime and transcribe rows by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43037
- fix(proxy): pass team member spend rows as jsonb so a $0 flush cannot poison the pool connection by @ryan-crabbe-berri
  in https://github.com/BerriAI/litellm/pull/43029
- fix(vertex_ai): keep batch output_file_id null until Vertex reports outputInfo by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43030
- fix(playground): stop following streamed tokens, add jump to bottom button by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42968
- fix(cost-map): drop the priority input price from vertex gemini-2.5-flash-image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43050
- feat(compat-matrix): resolve and install the Claude Code CLI per run by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43038
- test(e2e/ui): hide the LiteAdmin button in the shared admin session by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43033
- ci: fix the litellm-tests unit job (sysmon, codecov on failure, env -i allowlist, selection errors, reruns param) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42900
- test: take keys out of the legacy proxy, enterprise and mcp unit tests before moving them by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42901
- feat(terraform): add display_name to litellm_model resource and model data sources by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42987
- feat(proxy_cli): add --validate_config dry-run flag by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41705
- fix(e2e): skip unpublished npm versions in the Claude Code PR-gate resolver by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43053
- chore(cost-map): move azure gpt-realtime-2.1-mini deprecation date to the later Models API date by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43058
- docs(github): require UI before/after screenshots and intentional UX change note in PR template by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43021
- ci: move caching, proxy-extras, gateway and enterprise tests into tests/unit and run them from litellm-tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42902
- feat(proxy): let callbacks filter the model listing routes per caller by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43027
- ci: move tests/proxy_unit_tests to tests/unit/proxy and run the proxy-db shards from litellm-tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42903
- ci: move provider-independent MCP tests into tests/unit and run mcp-integration from litellm-tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42904
- fix(vertex_ai): translate /v1/responses batch rows through the Responses-to-Chat bridge by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43042
- fix(cost-map): add vertex priority prices for gemini-3-pro-image-preview and batch price for gemini-embedding-001 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43069
- feat(agents): add optional per-agent kill switch webhook by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42841
- fix(proxy): stop /utils/transform_request from calling the provider and blocking the event loop by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33954
- fix(ui): explain unbackfilled key lifetime spend and ship a backfill script by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42967
- chore(cost-map): add video input price to gemini 3.8 live rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43073
- fix(cost-map): drop cache read price from vertex gemini-2.5-flash-image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43078
- docs(e2e): carve harness tests out of the no-unit-tests hard rule by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43076
- fix(mcp): cap an agent key's tools at what the invoking user and team may call by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/42478
- feat(spend): capture-rate check of LiteLLM spend against the OpenAI bill by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43044
- ci: run the claude_code harness unit-test trees in the lint job by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43077
- fix(cost-map): sync openrouter deepseek v4 and glm-5.3-flash prices, add mistral-large-2512 by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43090
- feat(cost-map): add fireworks glm-5p3 US-only rows and kimi-k3-us priority prices by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43092
- feat(ui): offer reset of custom member budgets when team default changes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42835
- fix(router): serve Responses turns from a sibling when the encrypted content origin has no boundary peer by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43015
- chore(cost-map): sync gemini priority, flex and video token prices from the Gemini API pricing page by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43091
- feat(cost-map): add fireworks deepseek-v4p1-flash US-only rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43097
- fix(router): match provider-prefixed fallback keys for bare model groups served by wildcard deployments by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43062
- fix(bedrock): map Anthropic batch row params the way real time does by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43087
- feat(ui): make the audit log detail drawer wider and resizable by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42808
- feat(proxy): enforce tpm_limit and rpm_limit set on tag objects by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41807
- feat(rust_bridge): read secrets through Python from Rust routes and declare Rust-only routes with NO_PYTHON by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43057
- refactor(ocr): remove the Python OCR execution path and require the Rust route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43081
- fix(spend): attribute CLI session spend to the per-user cli-session alias instead of the hashed session token by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/40541
- test(e2e): pin end-user and tag attribution from Codex-style headers on /v1/responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43093
- fix(vertex_ai): return chunk content, extractive text, and structData from search_api vector store hits by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43100
- feat(lint): cap comprehensions at one for and one if clause (LIT014) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42650
- chore(cost-map): add openai deprecation dates from the deprecations page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43102
- chore(cost-map): add gemini tts batch output prices from the Gemini API pricing page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43103
- feat(proxy): let team admins update member key budgets when enabled by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42555
- fix(vertex_ai): surface the Gemma container's own error inside a 200 :predict response by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43075
- chore(cost-map): add azure retirement dates from the retired Foundry models page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43104
- fix(fal_ai): price nano-banana-2 and nano-banana-pro image generations by resolution by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43101
- chore(cost-map): add computer-use-preview deprecation date from the openai deprecations page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43116
- fix(proxy): authorize key model aliases the same way as team aliases by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43049
- chore(cost-map): add azure retirement dates for command-r-plus and gpt-4 by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/43117
- fix(vertex_ai): stop advertising OpenAI platform-only params on Gemma and Llama routes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/43079
- fix(router): honor disable_fallbacks on mid-stream fallback by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43111
- refactor(types): declare litellm-owned kwargs as typed objects and derive the lists from their fields by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42843
- chore: bump litellm-enterprise 0.1.70 -> 0.1.71, litellm-proxy-extras 0.4.101 -> 0.4.102 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43120
- fix(cost): apply a deployment's pricing override to realtime sessions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43114
- refactor(rust): extract the host coroutine into its own crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43129
- chore(cost-map): add together-ai deprecation dates for gpt-oss-20b and gemma-4-31B-it by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43127
- feat(mcp): allow ["*"] wildcard in mcp_tool_permissions to grant all current and future tools by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43108
- ci: cut rc/<X.Y.0> off main every Friday at 3am Pacific by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43121
- fix(anthropic): keep the replayed prefix byte-stable for preserved thinking on chat completions by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42630
- feat(providers): add Nadir intelligent-router provider (nadir/auto) by @doramirdor in
  https://github.com/BerriAI/litellm/pull/33227
- fix(together_ai): backfill deprecation_date from Together deprecation history by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43135
- test(e2e): cover Azure code_interpreter container files by native id with a service-account key by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43122
- fix(router): await budget redis pipeline before sync reads (internal copy of #32618) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43125
- chore(cost-map): add openai cached image input prices from the pricing page by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43143
- feat(langfuse)!: migrate the sdk callback to langfuse v4 by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/36741
- fix(key_management): count team unified access group MCP servers when validating key MCP grants by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41231
- fix(ui): group cost optimization cache leakage by model group by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43008
- fix(presidio): mask streamed /v1/messages output when the first upstream read is a keepalive, a data-less ping, or a
  split utf8 character by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43023
- test: backport stale and state-leaking test fixes to rc/1.104.0 (#43266) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43267
- chore: backport CI fixes, #43206 and Rust changes to rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43338
- fix(s3_v2): backport #43022 to rc/1.104.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43354
- chore: rebuild Admin UI bundle for rc/1.104.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43372
- chore: backport CircleCI speedups (#43347) and cost-map fixes (#42951) to rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43366
- revert(usage): remove the top-N key cap, its follow-ups and the daily global spend rollup code from rc/1.104.0 by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/43385
- fix(streaming): backport text-completion usage chunk fix (#43047) to rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43402
- test(e2e): report batch cleanup leftovers as a plain UserWarning on rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43406
- test(e2e): skip the LangSmith batch serialization e2e on rc/1.104.0 until CI has a LangSmith key by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43418
- test(unit): stop test modules from putting their own directory on sys.path on rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43420
- fix(proxy): unregister logging callbacks removed from the stored config on rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43432
- chore(release): sync rc/1.104.0 to v1.104.0-rc.2 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43825
- fix(proxy): backport #43962 to rc/1.104.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44054
- chore(release): backport #43948, #44109, #44124 to rc/1.104.0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44156
- revert: backport of #43948, #44109, #44124 to rc/1.104.0 (#44156) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44212
- chore(release): backport #44066 to rc/1.104.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44216
- fix(proxy): enforce the migration check by default and stop building SpendLogs indexes in migrations (rc/1.104.0) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44206
- chore: bump litellm-proxy-extras to 0.4.102.post1 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/44224
- test(integration): opt the config pass-through spend-log case into auth (rc/1.104.0 backport of #44265) by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/44267
- test: fix three order-dependent and timing-flaky tests (rc/1.104.0 backport of #44271) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44280
- chore(release): backport #44277 to rc/1.104.0 and bump oauthlib by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44304
- chore(release): backport #44283 and part of #44229 to rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44312
- chore(release): backport part of #43902 and #43983 to rc/1.104.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/44332
- fix(proxy-extras): keep the post-migration sanity check from building the hand-built SpendLogs indexes by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/44397

## New Contributors

- @chopratejas made their first contribution in https://github.com/BerriAI/litellm/pull/41560
- @Zechereh made their first contribution in https://github.com/BerriAI/litellm/pull/41099
- @philschmid made their first contribution in https://github.com/BerriAI/litellm/pull/42465
- @patel-26meet made their first contribution in https://github.com/BerriAI/litellm/pull/39311
- @togear made their first contribution in https://github.com/BerriAI/litellm/pull/41033
- @Pawan-Shahane made their first contribution in https://github.com/BerriAI/litellm/pull/41979
- @SiluPanda made their first contribution in https://github.com/BerriAI/litellm/pull/40204
- @ahamedshaik16 made their first contribution in https://github.com/BerriAI/litellm/pull/42966
- @doramirdor made their first contribution in https://github.com/BerriAI/litellm/pull/33227

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.103.0...v1.104.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.2
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.103.2/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.2
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- chore(release): sync stable/1.103.x to v1.103.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43824
- fix(proxy): backport #40541, #43642, and #43656 to stable/1.103.x for v1.103.2 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43897
- fix(anthropic): backport #42152 and #42288 to stable/1.103.x by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/43662
- fix(proxy): backport #43962 to stable/1.103.x by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43984

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.103.1...v1.103.2

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.1
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.103.1/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.1
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.103.0...v1.103.1

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.103.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.103.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(responses): translate the reasoning object into a chat-completion reasoning effort by @joshgarnett in
  https://github.com/BerriAI/litellm/pull/36363
- fix(proxy): bound tool and guardrail index create_many by the spend-log statement budgets by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40561
- fix(mcp): require admission for delegated OAuth by @joshua-berri in https://github.com/BerriAI/litellm/pull/40923
- fix(logging): log one bounded summary for a burst of timed-out LoggingWorker callbacks by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/40912
- fix(fireworks): resolve short model names to long cost map keys by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40929
- ci: remove main branch source guard by @yuneng-berri in https://github.com/BerriAI/litellm/pull/40172
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/40942
- fix(spend_logs): store litellm_call_id and match it in request_id lookups by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39068
- fix(auth): refresh lite login session token grants from the live user and team rows by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40657
- feat(bedrock): support file delete and list for S3-backed managed files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39836
- fix(proxy): gate the webhook test alert on proxy admins by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40814
- fix(ui): hide admin write-form tabs on the models page from view-only admins by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38867
- fix(anthropic-adapter): surface mid-stream provider errors as Anthropic error events by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/33352
- docs(github): add an Affected release section to the PR template by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/40618
- docs(e2e): ban unit tests under tests/e2e by @yassin-berriai in https://github.com/BerriAI/litellm/pull/33852
- fix(router): preserve Azure Entra ID params in reusable credentials by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40889
- docs(user endpoints): remove unsupported soft_budget param from user docstrings by @shivamrawat1 in
  https://github.com/BerriAI/litellm/pull/36585
- feat(friendli): auto-sync Friendli model metadata into price registry by @Lee-Si-Yoon in
  https://github.com/BerriAI/litellm/pull/35918
- build(deps): bump smol-toml to 1.8.0 to clear GHSA-7w5x-hrqm-74c2 in osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40478
- fix(bedrock_mantle): price GovCloud regions from the regional cost row and accept region-prefixed model names by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/39846
- chore(ci): remerge internal staging by @yuneng-berri in https://github.com/BerriAI/litellm/pull/40943
- test(auth): freeze the cache clock in auth prefetch tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40996
- feat(jwt): allow virtual_key_claim_field per issuer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40927
- fix(cost): bill cached realtime audio tokens at the audio cache-read rate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40627
- perf(logging): skip correlation contextvar stamping when request_correlation_in_logs is off by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41054
- feat(pricing): add azure gpt-chat-latest rates and drop retired friendliai llama-3.1 entries by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40976
- build(deps): re-suppress GHSA-h7x2-h6g9-p789 in osv-scan on main, mlflow still has no fixed release by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41104
- fix(otel): cap per-index OpenInference message attributes span-wide by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40562
- feat(proxy): add general_settings.allowed_file_extensions for /v1/files uploads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41106
- fix(proxy): forward provider request id headers on mapped error responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40925
- fix(router): name the all-deployments-in-cooldown error on 429 responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40995
- fix(ui): show the team alias on the model info page and in its raw JSON by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40992
- feat(proxy): honor LITELLM_DISABLE_ACCESS_LOG_PATHS to drop noisy uvicorn access log lines by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41096
- fix(prometheus): label pre-call rate limit failures with the resolved api_provider by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41059
- perf(proxy): serialize /model/info listing once with orjson by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41114
- fix(utils): stop wrapper_async submitting the sync success handler twice by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41115
- fix(redis): log a timeout streak once per interval instead of one line per cache call by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40817
- fix(router): record flat retry attempts and cap retries from attempted_retries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40930
- refactor(prometheus): source PROXY_LLM_PROVIDER_FALLBACK from litellm.constants by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41118
- fix(proxy): hide default credentials login hint when UI_PASSWORD is set by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41107
- fix(cli): show routed models and session stats for LLM API keys by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41116
- fix(bedrock/realtime): propagate deferred Nova Sonic stream failures to the router by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41064
- fix(proxy): keep org admins' own team memberships in other orgs visible on team list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41086
- feat(model_info): provider-scoped fill_missing_for_providers backfill from fallback generalization rules by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41093
- fix(auth): load team membership once per request and skip prisma on an L1 hit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41102
- refactor(harness): expand independent trace coverage by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/41120
- fix(proxy): release max_parallel_requests slot when a realtime session ends without LLM callbacks by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41113
- fix(router): cool down team deployments on 429 when a sibling serves the same public model by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40991
- fix(ui): move tags typed into key metadata JSON into the Tags field by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41023
- fix(ui): let team admins grant a team all proxy models by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40196
- chore(lint): graduate 12 rules from the strict-gate ratchet by @HUAHAODIA in
  https://github.com/BerriAI/litellm/pull/41048
- test: add dedicated CircleCI integration contract foundation by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41066
- fix(utils): keep litellm params out of provider request bodies by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41018
- fix(openai): keep extra_headers out of the chat request body on the httpx handler path by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41141
- test: cover persisted updates and warmed authorization policies by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41070
- fix(proxy): resolve x-litellm-call-id from response metadata when routes omit call_id by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41056
- chore(prices): sync Vertex AI prices: 14 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/40955
- ci(codeql): exclude noisy Python quality queries by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41142
- feat(proxy): predict prompt-cache costs across deployments by @tin-berri in
  https://github.com/BerriAI/litellm/pull/40877
- fix(prompt_security): keep polling file sanitization through non-terminal statuses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41131
- fix(health): skip background health check DB writes when the latest-row read fails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41145
- feat(model_armor): logging_only mode scans completed streams after delivery by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40702
- fix(bedrock guardrails): derive contextual grounding source and query from plain messages by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41132
- fix(cli): drop enum.StrEnum so the CLI imports on Python 3.10 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41046
- fix(responses): route mid-stream error events through exception_type so content_policy_fallbacks fire by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40988
- fix(cost): bill gemini-embedding-2 per token and stop double charging audio by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41157
- test: bind management E2E callers and isolate JWT actors by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40892
- fix(headroom): protect cache_control-marked rows anywhere in history by @rad-p44 in
  https://github.com/BerriAI/litellm/pull/40315
- test: add strict stateless provider replay identity by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41149
- fix(ci): test checked-out model pricing in unit jobs by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41181
- fix(guardrails): write per-message guardrail rewrites back onto Responses input items by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40939
- fix(proxy): log the provider usage on deferred /v1/messages calls and price cache writes without a creation rate by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41172
- fix(guardrails): record not_run evaluation when scoping leaves nothing to scan by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39050
- fix(responses): preserve provider affinity by @AaronHowell in https://github.com/BerriAI/litellm/pull/40228
- fix(sdk): keep body and proxy headers on BadRequestError mapped from a litellm_proxy 400 by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/40994
- fix(responses): hoist Codex additional_tools input items into the chat bridge tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40989
- fix(router): honor team and key provider weights by @tin-berri in https://github.com/BerriAI/litellm/pull/41072
- test(e2e): verify streamed answers and tool continuation by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41194
- fix(cli): label router costs and simplify the routed-model header by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41186
- test(spend): reconcile concurrent requests and daily activity by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41188
- fix(guardrails): scan the Anthropic top-level system prompt and tool_use arguments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40984
- fix(router): count num_retries_per_request across fallback hops by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41191
- fix(bedrock): grant rerank, retrieve, agent, and agentcore actions in the web identity session policy by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41168
- fix(vertex-live): bill Gemini Live sessions end to end (internal copy of #37075) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40915
- fix(health): resolve litellm_credential_name in realtime health checks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41173
- feat(proxy): unified custom_key_policy hook for key generate, update and regenerate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40921
- fix(proxy): enforce custom_key_update policy on /key/regenerate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40695
- fix(router): preserve session model choice within each complexity tier by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41174
- test(pricing): let synced GovCloud Bedrock rows cite the AWS price list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41263
- docs(github): ask for interactive coding-tool proof in the PR template by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41257
- feat(proxy): add POST /management/v1/users/bulk for batched user and team membership creation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41028
- fix(credentials): answer 409 on a credential name collision, make Terraform adoption opt-in by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40917
- feat(proxy): add POST /management/v1/users/bulk_delete and POST /management/v1/teams/{team_id}/members/bulk_delete by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41039
- fix(proxy): list directly assigned team models in model access errors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41256
- feat(auto-router): allow opted-in team members to manage their routers by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41175
- build(rust-bridge): add typed _native stub and validate it with mypy.stubtest by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41180
- feat(guardrails): add new upstream presidio pii entities including german set by @MvdB in
  https://github.com/BerriAI/litellm/pull/36775
- fix(responses): filter bridged kwargs like the native Responses path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41144
- test(e2e): cover the reliability retry, cooldown, fallback, and routing-strategy cells by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39857
- fix(anthropic): add the per-turn-control beta when a message carries output_config by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41189
- fix(router): bind per-request routing_strategy override selectors to the request's callbacks by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41178
- feat(proxy): bind JWT claims to registered agents via agent_id_jwt_field by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40904
- fix(proxy): enforce organization budgets when max_budget is 0 by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/41271
- fix(alerting): send llm_exceptions Slack alert for 5xx HTTPException and ProxyException by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41125
- fix(headroom): protect the cached prefix through the last cache_control breakpoint by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41161
- fix(utils): cache custom HuggingFace tokenizers across /utils/token_counter requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41216
- fix(router): keep weighted routing when a deployment id equals a model_name by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41156
- feat(router): add capability classifier as Fuse foundation by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41270
- fix(proxy): keep access-group raw SQL writes on the writer while writer_unavailable is stale by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41283
- fix(prometheus): count 401 auth failures in litellm_proxy_failed_requests_metric by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41170
- test: drop tests that pin vendor facts and add the CLAUDE.md rule by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41269
- fix(proxy): run the remaining inline token counts off the event loop by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40262
- fix(proxy): log blocked streaming guardrail responses as failures, not success by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40191
- feat(proxy): add tpd_limit (tokens per day) for batch submissions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40997
- fix(proxy): reconcile budget reservation before enqueuing spend to the DB by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40310
- fix(xai): stop sending web_search_options to xAI's retired Live Search path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38278
- feat(terraform): add tpm_limit, rpm_limit, budget_duration, allowed_models to litellm_team_member_add by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38682
- fix(rerank): bill Vertex search_units from input records and give every rerank response a unique id by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/35180
- fix(router): stop counting caller-set timeout 408s toward deployment cooldown by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41230
- feat(router): add Fuse V2 classifier after capability forecasting by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41272
- fix(proxy): keep client User-Agent on auth failure spend logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41291
- fix(proxy): reset budgets by decrementing pre-reset spend instead of zeroing rows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41279
- fix(xai): honor nested web_search filters on the xAI Responses API by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38268
- fix(router): stop registering a caller-supplied credential as a router deployment by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/41289
- fix(router): accept custom_provider_map providers before the first completion call by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41300
- fix(proxy): return 400 instead of 500 for lone surrogate escapes in request body by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41297
- fix(langsmith): keep events appended during an in-flight flush instead of clearing them by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41288
- fix(logging): track spend for streams a deployment hook converted to non-streaming by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41171
- fix(bedrock): sanitize client tool_call ids to Bedrock toolUseId constraints by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40872
- fix(passthrough): attribute Vertex passthrough successes to the resolved router deployment by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41307
- feat(ui): persist Models table search, filters, sort and page in the URL by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41296
- fix(jwt-auth): scope JWT key mappings by issuer to prevent cross-issuer collisions by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/41281
- feat(openai): add openai_system_messages_first to put system messages first for prompt caching by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41304
- feat(ui): add custom request headers to the API Playground by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41309
- feat(cli): sync Codex /model picker from proxy /v1/models in lite codex by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40476
- chore: bump litellm-enterprise 0.1.67 -> 0.1.68, litellm-proxy-extras 0.4.97 -> 0.4.98, litellm 1.102.0 -> 1.103.0 by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/41321
- feat: add aihubmix provider pricing entries by @IToSSc in https://github.com/BerriAI/litellm/pull/41179
- feat(auto-router): add per-model Fast mode toggle by @tin-berri in https://github.com/BerriAI/litellm/pull/41282
- fix(proxy): include litellm_call_id in LLM API exception logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41205
- fix(proxy): keep yaml pass-through endpoints visible to auth after db overlay by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41303
- fix(proxy): resolve router_settings.model_group_alias before key/team model auth by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41308
- fix(ui): block usage export and flag the range when a spend page fails by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41294
- fix(vertex_ai): bill Gemini Omni Interactions usage and Veo sampleCount on passthrough by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41322
- fix(proxy): honor LITELLM_LOG for uvicorn and proxy extras loggers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41306
- fix(cost): price native Responses WebSocket turns at their returned service_tier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41318
- fix(proxy): key model rpm/tpm override takes precedence over team model limit by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41302
- fix(proxy): track per-member organization spend by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41255
- feat(proxy): add /nvidia_nim passthrough route for NIM object detection and OCR /v1/infer by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41316
- feat(model_info): add provider-neutral Gemini 2.5+ chat baseline fallback generalization by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41320
- fix(spend): sum multi-round session duration in logs UI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35388
- feat(router): limit unlicensed Capability and Fuse v2 routers to one each by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41326
- fix(guardrails): resolve caller identity from metadata buckets in custom code guardrail by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41126
- fix(e2e): onboard dashboard users through invitations by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41319
- feat(guardrails): add Microsoft Agent 365 MCP tool-call guardrail by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38241
- test: drop remaining tests that pin cost-map vendor facts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41298
- feat(ui): show average response time per model in usage model activity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41313
- fix(proxy): preserve Anthropic pricing modifiers in router savings by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41341
- feat(guardrails): support pre_call and during_call modes for llm_as_a_judge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41128
- fix(gemini): propagate the provider's modelVersion to the response model by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41338
- fix(fireworks-ai): bill cache-write, reasoning and audio tokens via the shared cost calculator by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41339
- feat(guardrails): singulr v2 API contract with logging_only, pre_mcp_call and post_mcp_call by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/41329
- ci(image-scan): ignore zlib CVE-2026-85091 until Wolfi ships the fix by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41353
- feat(e2e): reuse exact provider responses for 24 hours by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41346
- fix(xai): keep 'instructions' on the xAI Responses API so system messages survive web search by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38254
- feat(ui): configure capability and Fuse v2 classifiers by @tin-berri in https://github.com/BerriAI/litellm/pull/41315
- fix(anthropic): tolerate message_delta events without usage when streaming by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41336
- test(router): ignore deployment-selection logs in the fallback log assertion by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41358
- test(proxy): assert budget resets decrement the cleared spend by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41359
- fix(e2e): expect models filters to persist after reload by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41348
- fix(e2e): record cookie-setting provider responses and keep prompt-caching tests live by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41366
- fix(responses): recount tokens when a streamed response completes without usage by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41337
- fix(ui): simplify Capability and Fuse advanced routing options by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41371
- fix(mcp): authorize JWT OAuth credential persistence by @joshua-berri in https://github.com/BerriAI/litellm/pull/41314
- feat(router): stream shadow traffic and fan out silent_model to multiple targets by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41368
- perf(content_filter): scan a bounded window per streamed chunk by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41407
- fix(proxy): hide model allowlist from client-facing model access denied errors by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41310
- feat(http): opt-in outbound HTTP/2 for httpx clients by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41268
- refactor(rust): remove gateway, config, router, realtime, and Rust trace-parity instrumentation by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41432
- fix(guardrails): don't add post_call output scan for MCP-only Presidio modes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40571
- chore(prices): sync Azure, Azure AI, Gemini, OpenAI, Bedrock, Together AI, Fireworks and Vertex prices: 278 models, 59
  new, 30 deprecated by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/41154
- fix(rag): forward retrieval_filter from retrieval_config to vector store search by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/34427
- refactor(rust): extract auth and cache crates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41464
- fix(proxy): default litellm_trace_id to the OTel server span trace id by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41386
- chore(codeowners): add ryan and kerry as owners of the cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41333
- fix(responses): guard empty-choices chunks in the Responses API streaming bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/34455
- chore(prices): sync Google Gemini prices: 22 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41457
- fix(bedrock): forward userContext in Knowledge Base Retrieve requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41475
- ci(rust): split rust jobs, use nextest and Swatinem/rust-cache by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41480
- fix(fireworks_ai): flatten dict-form reasoning_effort to its effort string by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41335
- fix(proxy): never forward the LiteLLM virtual key to Anthropic on the /anthropic passthrough by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41340
- fix(proxy): rename AWS Secrets Manager secret when key alias changes by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41468
- feat(otel): promote nested request metadata keys to litellm.metadata.* span attributes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41462
- fix(proxy): sync AWS Secrets Manager on body-less key regenerate and key alias changes by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41458
- fix(http_handler): keep a handler alive while a response it issued is still reading by @max-sixty in
  https://github.com/BerriAI/litellm/pull/34829
- fix(bedrock): make prompt caching work on the Nova InvokeModel route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41343
- ci(migrations): flag defaulted ADD COLUMN on request-log tables by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41460
- feat(prometheus): add customer (end_user) budget gauges by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41472
- fix(otel): drop None metric and event attributes before OTLP export by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36815
- fix(anthropic): carry the served model from message_start onto stream chunks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41446
- fix(models): rolling registry audit: Gemini latest aliases, Nova cache pricing, OpenRouter/Together sync, Mistral GLM
  5.3, Azure snapshots, Grok caching by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41112
- fix(router): count TPM/RPM usage before building rate-limit headers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41474
- feat(guardrails): release buffered stream chunks after each passing scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41425
- fix!: re-check budget on router fallback targets by @runjivu in https://github.com/BerriAI/litellm/pull/41379
- refactor(ocr): move file preparation from the python bridge into litellm-core by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41489
- feat(s3): add s3_log_prompts_only option to log prompts without responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41327
- feat(team): team-level model_max_budget with key-level overrides by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41330
- feat(keys): filter /key/list by active, expired, revoked or deleted status and serve deleted keys from /key/info by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41311
- feat(proxy): expose lifetime total_spend on virtual keys by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41403
- fix(proxy): release completed max-parallel slots promptly by @elifozdamar in
  https://github.com/BerriAI/litellm/pull/40843
- feat(ui): accept ssh clone urls when registering a skill by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35418
- fix(prices): dedupe Nova cache_read_input_token_cost keys left by a text merge by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41496
- fix(otel): propagate W3C trace context on HTTP and WebSocket passthrough by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40669
- fix(proxy): remove duplicate user budget hook that 429'd zero-cost models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41345
- test(logging): pick this test's own records out of the shared log batch by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41487
- test(together_ai): move request-shape checks to the mapped file, drop the live ones by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41360
- feat(ui): shared URL-state layer for tables and tabs by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41331
- feat(e2e): make the provider cache reusable across builds and mount Bedrock behind it by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41402
- fix(mcp): fail closed on missing upstream credentials by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41364
- feat(rust): scaffold Redis cache crate by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41501
- fix(dashscope): forward reasoning_effort to the provider by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/37506
- fix(proxy): carry litellm_call_id through endpoint specific error logs and failure responses by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41356
- fix(proxy): retry rate-limit fallbacks from a pristine request snapshot by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40596
- fix(gemini): map minimal thinking to low for Gemini 3.7 and 3.8 Flash by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41201
- fix(proxy): stop forwarding LiteLLM credential headers on Bedrock agent-runtime passthrough by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41504
- fix(streaming): estimate interrupted Anthropic stream usage from reasoning_content by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41503
- fix(azure_ai): route Responses API to native /openai/v1/responses for Foundry Models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/33856
- fix(proxy): show all model groups to proxy admins in /model_group/info by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41094
- feat(proxy): let proxy admins choose which team fields team admins may edit by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39996
- fix(bedrock): neutralize orphaned tool blocks instead of raising or injecting a dummy tool (internal copy of #31400)
  by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41513
- feat(ui): persist organizations and projects list, detail tab and key table state in the URL by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41445
- fix(bedrock_mantle): accept and forward verbosity on gpt-5.x chat completions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41509
- test: cover database transactions and persisted accounting by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41073
- test: provider wire contracts, streaming and recovery by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41075
- fix(mcp): count admin static headers as api_key credential slots by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41514
- ci: auto-merge provider-info-sync PRs when CI, Greptile and Bugbot are clean by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41494
- feat(rust): add standalone framing crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41500
- fix(proxy): enforce tag budgets for tags added by guardrails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40842
- fix(utils): run post-call deployment hook on converted chat streams by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41495
- fix(e2e): bind provider-cache recordings to the deployment's test, not the serving process by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41520
- test: add extension and browser integration contracts by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41078
- fix(logging): scan each log record once and collapse base64 payloads before the secret regex by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40934
- fix(spend_tracking): attribute router-rejected requests to the model group provider by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41507
- feat(router): discover token limits for hosted OpenAI-compatible models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41508
- feat(proxy): let team admins edit rpm_limit and max_budget when enabled by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41525
- fix(otel): fit per-index OpenInference messages to the span's remaining attribute budget by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41498
- test(aws): verify rotated secret value by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41524
- test(e2e): read a deleted key back as deleted, not as a 404 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41551
- fix(otel v2): map the caller's Langfuse user, session and tags onto the root and generation spans by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41140
- test: fix seven tests left stale by #41311, #41337, #39996, #41310, #41289 and #41315 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41527
- test(budgets): cover management null handling by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41563
- test(e2e): drop the auto-router select "opens below" spec by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41568
- fix(guardrails): stream Prompt Security post_call redactions in incremental_diff mode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41558
- fix(guardrails): give post-call scans the scoped request conversation and tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41220
- feat(openrouter): add stealth/union-alpha to the model cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41576
- test(management): cover project authorization lifecycle by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41573
- feat(rust): map Anthropic Messages transformations by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/41531
- fix(e2e): clear the three standing errors in the scheduled Buildkite suite by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41616
- refactor(rust_bridge): declarative route catalog and shared runtime selection by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41479
- fix(mock_completion): keep the resolved provider so router custom pricing resolves for azure_ai deployments by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41623
- fix(mcp): restrict health discovery to virtual key grants by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41609
- fix(mcp): preserve request-selected guardrails during tool execution by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41619
- refactor(ocr): mirror Python provider layout and preserve tests by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/41550
- test(fireworks_ai): stop pinning vision support on minimax-m3 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41627
- perf(spend_tracking): index LiteLLM_SpendLogs by (api_key, startTime) by @etiennechabert in
  https://github.com/BerriAI/litellm/pull/37983
- fix(proxy): reject non-string model with 400 and log its spend as unknown-model by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41633
- test(together_ai): stop pinning successor deprecation status by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41635
- chore(prices): sync Together AI prices: 6 models, 6 deprecated [sync failed: Google Gemini] by
  @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/41570
- fix(budgets): page end-user cache invalidation after a budget reset by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41488
- chore: bump litellm-proxy-extras 0.4.98 -> 0.4.99 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41659
- fix(tests): resolve the integration support package without run.py's PYTHONPATH by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41373
- fix(ui): keep untimed guardrail entries on the request lifecycle by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41374
- fix(anthropic-bridge): convert mid-conversation system turns to user turns on /v1/messages to chat completions by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41493
- fix(bedrock): support aws-sdk-bedrock-runtime 0.10/0.11 in Bedrock Realtime by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41542
- feat(cli): deprecate the litellm-proxy entrypoint in favour of lite by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41673
- fix(scim): align pagination `count` validation with RFC 7644 by @zachbernstein-sdx in
  https://github.com/BerriAI/litellm/pull/41444
- fix(bedrock): never emit Converse cachePoint for OpenAI-family models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41419
- fix(images): stop forwarding the raw image[] and mask[] form keys by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39512
- feat(management_v1): bulk update team member budgets by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41632
- refactor(rust): extract provider translations by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41690
- feat(cli): rename lite autoroute up/down to start/stop, keeping the old names as deprecated aliases by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41672
- fix(responses): keep the addressed response id off bridged provider requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41689
- fix(license): let a wildcard allowed_features license grant the auto_router feature by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41684
- fix(ui): list every provider in the cache leakage by-model table by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40875
- fix(team): keep a forked member budget's reset window and audit bulk member budget writes by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41686
- feat(proxy): add TypeSafe AI Jev evaluate passthrough with registry-priced spend tracking by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41607
- test(e2e): cover bedrock batch file upload and create in the us-gov-west-1 partition by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41536
- feat(grafana): add all-metrics dashboard and fix stale dashboard_v2 gauges by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41578
- fix(cost): price Azure PTU spillover requests at standard token rates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41569
- build(deps): bump soupsieve to 2.9.2 to clear the osv-scan advisories by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41703
- fix(fireworks_ai): restore supports_vision on minimax-m3 in the cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41699
- feat(policy_engine): explicit priority for policy attachment execution order by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41571
- feat(router): add TypeSafe Jev as a complexity router classifier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41615
- ci(auto-merge): stop requiring Greptile and Bugbot on price sync pull requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41678
- fix(ui): persist disabling cache control injection points on model update by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40632
- fix(bedrock): gate Invoke tool search on the model map for Opus 4.8 and gen 5 Claude by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41702
- fix(proxy): propagate db model renames to key, team, org, project and user model allowlists by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41694
- test: delete unit-test assertions that pin cost-map prices, limits and deprecation dates by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41443
- chore(tests): remove commented-out hf, petals and vertex ai completion blocks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41640
- chore(openai): drop commented-out legacy cost_per_token implementation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41641
- chore(proxy): delete deprecated unused litellm/proxy/_logging.py by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41642
- chore(proxy): remove unreferenced performance_utils profiling module by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41643
- test(streaming): remove commented-out retired-provider streaming tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41648
- refactor(langfuse): remove unreachable langfuse v1 logging path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41652
- test: remove 15 fully commented-out test files that collect no tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41654
- chore(tests): remove fully commented-out proxy test files and their CI entries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41660
- refactor(prometheus): remove unreferenced metric validators and pretty printers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41661
- chore(streaming): remove retired ai21/maritalk/baseten/azure raw-bytes handlers and dead palm completion code by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41662
- refactor(vertex_ai): remove constant-False is_using_v1beta1_features stub and its dead call sites by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41665
- fix(passthrough): keep target URL query when client sends no query params by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41448
- fix(responses): drop top_p for gpt-5 reasoning models when drop_params is set by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41469
- fix(ocr): keep a downloaded document inlined when callbacks intercept the request (#41550 follow-up) by @yuneng-berri
  in https://github.com/BerriAI/litellm/pull/41719
- fix(models): rolling registry audit: Azure retirement dates, Bedrock Mantle Grok 4.3 context window by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41597
- test(logging): add azure_spillover to the GCS pub/sub spend-log golden by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41729
- fix(proxy): forward every method on the typesafe pass-through route by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41723
- test(cost_map): stop pinning supports_reasoning absent on the openrouter o1 entry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41734
- fix(model_prices): add cache-read pricing to Mistral chat models missing it by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41736
- refactor(rust): isolate legacy callback contract by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41752
- test(cost_map): drop tests that pin provider-owned catalog values by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41763
- test(e2e/ui): wait for the filtered budget list before clicking a row action by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41756
- chore(prices): sync OpenRouter prices: 443 models, 191 new, 4 deprecated by @berriai-litellm-provider-info-sync[bot]
  in https://github.com/BerriAI/litellm/pull/41727
- fix(batches): bill Bedrock Titan embedding batch lines from inputTextTokenCount by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41767
- fix(proxy): persist only the keys a caller changed in save_config by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41748
- chore(prices): sync OpenRouter prices: 2 models, 1 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41770
- fix(proxy): run prompt injection heuristics off the event loop by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41541
- fix(proxy): evict jwt key mapping cache on user, team, org, and bulk key deletion by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41707
- refactor(ui): remove unused HelpLink and HelpIcon components by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41644
- chore(ui): remove orphaned ROLE_STYLES and RoleStyle from pretty messages view by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41645
- chore(ui): remove never-rendered GuardrailConfig mock component and its test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41646
- chore(ui): remove unused NewBadge component and its test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41647
- chore(ui): remove dead compareUI ModelSelector and its test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41649
- refactor(ui): remove unused createCredentialFromModel helper and CredentialValues interface by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41650
- refactor(ui): drop unused cost-tracking barrel re-exports and response types by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41651
- refactor(ui): drop unused rolesAllowedToSeeUsage, viewOnlyRoles and isViewOnlyRole exports by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41653
- chore(ui): remove unused access-groups type interfaces by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41655
- refactor(ui): remove dead networking exports and orphaned Claude Code marketplace helpers by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41656
- refactor(ui): remove dead useKeyList hook from key_list.tsx by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41657
- chore(ui): remove orphaned useDeleteProject hook and its test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41658
- refactor(interactions): remove expired use_legacy_interactions_schema shim by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41663
- refactor(rust): align crates with Python package layering by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41829
- chore(prices): sync OpenRouter prices: 15 models, 6 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41772
- refactor(proxy): make the config file win over the database by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41779
- fix(ui): let admins change a model's team from the model edit page by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40700
- fix(ui): show per-second pricing for video models instead of $0.00 token costs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39308
- fix(cost): bill cache-read tokens at the input rate when the map has no cache-read rate by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41832
- fix(responses): honor nested additional_drop_params paths by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40730
- feat(router): reject with 429 when a deployment's max_parallel_requests slots are all in use by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41555
- perf: defer fastapi and tiktoken BPE imports out of import litellm by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41585
- feat(proxy): add Amazon Transcribe pass-through with completion-time job pricing by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41515
- feat(proxy): per-key default budget for dynamically created customers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41636
- feat(mcp): show live gateway sessions by AI client and user by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41692
- ci: replace the title-similarity duplicate bot with a Codex semantic check by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40935
- feat(proxy): temporary budget increase for team members by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41620
- feat(vault): add separate login and secret namespaces for HashiCorp Vault by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41539
- feat(vertex_ai): stream GCS batch output files from /v1/files/{id}/content by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41506
- feat(a2a): reach Microsoft Foundry agents with Entra auth and versioned card discovery by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41511
- fix(azure): strip litellm format field from file and image content parts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41275
- ci: classify new issues into domain, provider, kind, priority and lift labels by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41695
- fix(router): validate routing_groups at save time and keep invalid DB groups from blocking SSO load by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41351
- fix(bedrock): send aws_session_tags on every STS call via one typed auth struct by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/40500
- fix(anthropic): register thinking-binding-controls-2026-08-01 in beta headers config by @clonylu in
  https://github.com/BerriAI/litellm/pull/41203
- feat(guardrails): add TypeSafe Jev relevance-based compaction guardrail by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41757
- feat(keys): let team service account keys use key management endpoints for their own team by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40807
- test(docs): read only the first column of the router_settings reference table by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41860
- fix(scim): accept entitlements and roles entries without a value on SCIM user PUT by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41830
- perf(proxy): split aggregated usage query into key-free rollups and bounded top-N keys by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41293
- chore(deps): bump anyio from 4.13.0 to 4.14.2 by @dependabot[bot] in https://github.com/BerriAI/litellm/pull/41846
- feat(proxy): limit repeated failed Admin UI sign-in attempts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40982
- fix(proxy): make SettingsStore.clear() terminate when the config file owns a key by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41862
- feat(vscode): add LiteLLM language model provider extension by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41865
- feat(mcp): let proxy admins force-close live MCP sessions and revoke stored user credentials by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41725
- feat(models): add qwen3.8 flash rows, fix Cohere embed v3 context, Bedrock Mantle and OpenRouter pricing by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41754
- fix(azure): keep api-version query after vector store search path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41384
- fix(router): honor stream_timeout on the SDK-native passthrough route (/v1/messages, /converse) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41875
- fix(proxy): track team member spend when the member has no budget by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41349
- feat(proxy): add Azure AI Speech pass-through route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41557
- fix(responses): stop managed Responses WebSocket from leaking litellm_params into provider request body by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33101
- feat(rust): port exception_type to litellm-core-utils by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41873
- fix(ui): show internal user email in logs table and log detail drawer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40737
- fix(router): report null cost for unpriced deployments instead of 0 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40878
- feat(azure_ai): support FLUX.2 flex images by @emerzon in https://github.com/BerriAI/litellm/pull/39424
- fix(mistral): accept reasoning_effort on all models and drop client_metadata for Codex compatibility by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41062
- feat(passthrough): deepgram streaming /v1/listen WebSocket passthrough with duration-based cost tracking by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41554
- test(ocr): declarative provider x auth x input matrix, fix Rust 401 mapping by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41884
- fix(proxy): classify Azure Speech short audio behind a prefixed api base by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41882
- feat(proxy): add LiteLLM_DailyGlobalSpend key-free rollup for the usage dashboard by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41324
- fix(proxy): keep requested model guardrails and key disable_fallbacks on rate-limit fallback by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41783
- fix(bedrock): carry s3_endpoint_url and s3_region_name into file content downloads by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41138
- ci(duplicate-check): let Codex reach GitHub from its sandbox by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41883
- fix(proxy): resolve model_group_alias to its target for /v1/models metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41483
- fix(proxy): reset sibling tpm/rpm counters when the shared rate limit window rolls over by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41838
- feat(ui): link MCP Servers page to the user's connected MCP servers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41888
- fix(proxy): name the blocking guardrail in x-litellm-applied-guardrails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41583
- fix(responses): merge deployment litellm_params into native websocket response.create frames by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41881
- feat: honor eager_input_streaming on Bedrock and Anthropic Claude tools by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41871
- fix(otel): keep caller traceparent and tracestate on pass-through relays by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41786
- ci: remove the dead Agent Shin triage workflows and scripts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41894
- fix: set vertex gemma-4-26b-a4b-it-maas context window to 262144 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41887
- refactor(rust): formalize legacy callback contract by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41885
- fix(gemini): preserve candidates with finishReason and no content (#40477) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41892
- fix(team): apply team_member_budget updates to members still on the team default by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41347
- fix(enterprise): resolve openai_moderations model at call time and default to omni-moderation-latest by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41895
- fix(proxy): track project spend and enforce project budgets additively by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41354
- fix(proxy): refuse config-owned keys on POST /config/update by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41868
- test(integration): cover off-peak pricing on a live proxy by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41901
- fix(proxy): requeue daily spend rows when the commit fails without the Redis buffer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41878
- fix(responses): emit typed streaming failure events by @zoroyihan7 in https://github.com/BerriAI/litellm/pull/40243
- fix(bedrock): clamp maxTokens to the 16-token minimum for OpenAI GPT and xAI Grok models on Converse by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41870
- chore(model_info): backfill reseller Gemini entries from provider catalogs and prune retired ids by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41902
- feat(mcp): allowlist MCP client applications at the gateway by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41667
- fix(schema): classify off_peak_pricing as a structured object in the model prices schema generator by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41847
- fix(rate_limiter): render the 429 reset time in UTC as labelled by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41911
- ci(issues): comment which release carries the fix when a pull request closes an issue by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41910
- feat(proxy): let team admins manage projects via team_admin_editable_team_fields by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41916
- fix(bedrock): sign batch retrieve and cancel with deployment credentials when AWS_BEARER_TOKEN_BEDROCK is set by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41904
- fix(websearch_interception): surface a failed search as a web_search_tool_result_error block and end the turn by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41905
- fix(cost_calc): default fireworks cached input to the documented 50% discount when the map has no cache-read rate by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41917
- fix(timing): anchor response duration and overhead at proxy receive time by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41891
- feat(xai): add speech-to-text (Grok Voice Transcribe) via /v1/audio/transcriptions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41914
- feat(rust): add litellm-http client pool and inject it into the OCR route by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41897
- feat(vertex_ai): stream Chirp speech-to-text over /v1/realtime by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41721
- chore: consolidate CLAUDE.md into AGENTS.md by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41921
- feat(proxy): serve the Claude Code gateway protocol under /claude_code_gateway by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/34267
- fix(responses): restore encrypted_content and apply affinity on the native WebSocket relay by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41893
- feat(proxy): add RFC 8693 token exchange for IdP JWTs on the gateway token endpoint by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41485
- fix(websearch): forward the deployment api_base to agentic follow-up calls on /v1/messages by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41918
- fix(proxy): parse role_permissions where it is read by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41924
- fix(responses): announce message item before text events in the chat completions bridge by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41564
- fix(proxy): unpin cost-map pricing copied into model_info and report pricing overrides by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41843
- feat(websearch): let the model emit objective + multi-query search shapes by @adssoccer1 in
  https://github.com/BerriAI/litellm/pull/40399
- fix(exceptions): keep internal_server_error as the public type of an upstream 500 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41930
- fix(proxy): dispatch llm_api_check moderation through during_call_hook by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41685
- fix(policy_engine): deliver guardrail text rewrites on multi-choice, unfinished, and envelope-less streams by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41933
- fix(anthropic): keep cache_control for Gemini targets on /v1/messages and normalize Anthropic ttl units by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41938
- fix(guardrails): stop the Javelin api_version default leaking into Azure Content Safety by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41941
- fix(alerting): clarify budget threshold messages by @gaurav-pandey-zocdoc in
  https://github.com/BerriAI/litellm/pull/39102
- fix(cost): carry image and video input tokens through the Responses usage bridge (internal copy of #36887) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41237
- ci(unit): fail a hung test in 120s with a traceback instead of idling the shard to its step timeout by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41948
- refactor(types): replace Any with proven types in 6 files by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41947
- fix(proxy): register transcribe as a known provider for model grants by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41926
- feat(batches): support Mistral files/batches and per-page OCR batch cost tracking (internal copy of #40484) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41934
- fix(utils): reject an untranslatable tool_choice with a 400 instead of a 500 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41234
- fix(proxy): keep request metadata out of the cost tracking failure alert by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41950
- fix(masker): memoize shared nodes and fail closed past the depth cap by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41952
- fix(responses): drop tool_search and local_shell in the chat completions bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41953
- fix(rag): resolve registry stores on /v1/rag/ingest and reject providers without ingestion by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41940
- fix(azure): send the resolved Entra ID token on image generation requests by @abhirup7 in
  https://github.com/BerriAI/litellm/pull/40147
- fix(proxy): keep the raw client model out of spend logs for rejections outside the router by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41943
- fix(cost): resolve dated openai/azure snapshots to their undated cost map entry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41423
- fix(proxy): /key/bulk_update writes only the fields each item carries by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41949
- fix(cost): bill DeepSeek V4.1 Flash and V4 Pro at off-peak rates outside peak hours by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41960
- test(cost): point dated snapshot tests at a date the cost map cannot carry by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41971
- fix(proxy): refuse runtime writes to config-owned settings by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41931
- refactor(rust): centralize layered settings resolution by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41969
- test(utils): isolate dated model fallback from pricing additions by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41975
- test(response_metadata): anchor detailed-timing test on a fixed instant instead of wall clock by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41946
- test(integration): literal request/response cost tracking suite on a test-owned cost map by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41328
- chore(prices): sync Azure prices: 5 models, 5 deprecated by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41966
- feat(ocr): add Rust-only Textract and sign provider requests after host hooks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41977
- refactor(rust): use typed pyo3 APIs instead of getattr/import strings by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41981
- fix(router): enforce model tpm limits against shared redis usage across replicas by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41915
- feat(proxy): say when a stored setting is ignored because the config file owns it by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/41985
- fix(otel v2): summarize embedding vectors as Langfuse observation output by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41982
- fix(caching): scope automatic breakpoints to supported Claude transports by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41920
- fix(proxy): return 400 instead of 500 for /v1/responses without input by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41939
- fix(llmguard): accept proxy async call types by @yucheng-berri in https://github.com/BerriAI/litellm/pull/41787
- fix(model_prices): drop anthropic deprecation floors and correct azure gpt-4.1-nano retirement date by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41964
- fix(ui): show user attribution in Top Virtual Keys usage tables by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/40729
- chore(prices): sync OpenRouter prices: 172 models, 2 new by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41833
- fix(ocr): set DeepSeek OCR sampling defaults by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41992
- ci: remove auto-merge-price-sync workflow, the Devin sync automation merges price PRs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41993
- refactor(mcp): upgrade SDK2 while preserving legacy gateway behavior by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41718
- revert(guardrails): drop the scoped request conversation and tools from post-call scans (#41220) by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41986
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/41996
- test(unified_google_tests): use the Vertex global endpoint and retry 429s with backoff by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/41995
- fix(rust): refuse native routes in processes forked after the runtime started by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41987
- fix(terraform): unlink the registry docs entries that 404 on click by @shivamrawat1 in
  https://github.com/BerriAI/litellm/pull/42003
- fix(otel v2): map Responses API output onto the Langfuse generation output by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41991
- test(e2e): stop the config suite locking itself out of the shared proxy by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42008
- chore: bump litellm-enterprise 0.1.68 -> 0.1.69, litellm-proxy-extras 0.4.99 -> 0.4.100 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42025
- fix(proxy): close the config-ownership gaps QA found in the settings store by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42009
- fix(proxy): block project requests when max_budget is 0 by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/41997
- fix(auth): inherit org alias, budget and rate limits for JWT and team-linked keys by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41681
- feat(batches): run hosted_vllm batches inside LiteLLM by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41942
- fix(proxy): forward stream response attributes through the hook boundary and merge logged applied_guardrails by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42027
- feat(ui): configure web search interception from the Admin UI by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42007
- fix(azure): drop tool_choice when the request has no tools (internal copy of #41781) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42031
- fix(azure): tool choice without tools causes 400 by @dsteeley in https://github.com/BerriAI/litellm/pull/41781
- test(mcp): verify scoped execution and OAuth credential isolation by @joshua-berri in
  https://github.com/BerriAI/litellm/pull/41731
- test(e2e): cover MCP OAuth SSO and cold restart persistence by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/41909
- fix(proxy): estimate auto-router baseline costs from durable cache history by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41177
- fix(auto-router): show heuristic v2 score estimates in routing details by @tin-berri in
  https://github.com/BerriAI/litellm/pull/42001
- feat(router): add maintained Fuse model and harness presets by @tin-berri in
  https://github.com/BerriAI/litellm/pull/41617
- refactor(rust): rename legacy callback adapter crate by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42037
- Revert "test(mcp): verify scoped execution and OAuth credential isolation" by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/42039
- revert(e2e): remove MCP OAuth SSO and cold restart tests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/42040
- test(mcp): cover SDK redirect compatibility by @joshua-berri in https://github.com/BerriAI/litellm/pull/42033
- feat(ui): report whether the serving proxy has applied web search interception by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42042
- fix(test): unbreak the integration-cost and proxy_e2e_anthropic_messages CircleCI jobs on main by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42048
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42006
- feat(otel v2): opt-in llm_only span scope for Langfuse destinations and the operator Langfuse exporter by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41740
- test(e2e): point the Nova Sonic realtime test at nova-2-sonic by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42053
- fix(team): emit audit events for member_delete and role changes and carry the final roster on team create by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41840
- chore(prices): sync OpenRouter prices: 5 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42058
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in
  https://github.com/BerriAI/litellm/pull/42063
- chore: rebuild Admin UI bundle from main (build kXnLzJ6ylsRPmgSkCkCKM) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42054
- test(mcp): migrate the mcp test helpers to the mcp 2.x MCPServer API by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42075
- test(logging): add autorouter estimate keys to the GCS pub/sub spend-log golden by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42076
- test(batches): skip the Bedrock GovCloud batch e2e until its secrets are provisioned by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/42081
- fix(bedrock): backport the /v1/messages Invoke streaming pass-through to rc/1.103.0 (#42607) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/42658
- revert(usage): remove the top-N key cap and global spend rollup code from rc/1.103.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43326
- fix(proxy): backport team member spend jsonb flush to rc/1.103.0 (#43029) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43323
- fix: backport five regression fixes to rc/1.103.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43331
- chore: rebuild Admin UI bundle for rc/1.103.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43328
- fix(jwt,otel): backport session conversation id and JWT team header selection to rc/1.103.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43343
- fix(caching): stand default cache points down when extra_body hides a direct client mark by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43342
- test(integration): make rc/1.103.0 integration groups collect and pass again by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43382
- test(e2e): clear the two rc/1.103.0 e2e reds owned by upstream providers by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43388
- test(ci): fix the e2e and integration reds left on rc/1.103.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43391
- fix(streaming): backport text-completion usage fix and e2e provider-flake tolerance to rc/1.103.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43400
- fix(proxy): unregister logging callbacks removed from the stored config by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/43429

## New Contributors

- @joshgarnett made their first contribution in https://github.com/BerriAI/litellm/pull/36363
- @HUAHAODIA made their first contribution in https://github.com/BerriAI/litellm/pull/41048
- @rad-p44 made their first contribution in https://github.com/BerriAI/litellm/pull/40315
- @AaronHowell made their first contribution in https://github.com/BerriAI/litellm/pull/40228
- @MvdB made their first contribution in https://github.com/BerriAI/litellm/pull/36775
- @IToSSc made their first contribution in https://github.com/BerriAI/litellm/pull/41179
- @max-sixty made their first contribution in https://github.com/BerriAI/litellm/pull/34829
- @runjivu made their first contribution in https://github.com/BerriAI/litellm/pull/41379
- @elifozdamar made their first contribution in https://github.com/BerriAI/litellm/pull/40843
- @etiennechabert made their first contribution in https://github.com/BerriAI/litellm/pull/37983
- @zachbernstein-sdx made their first contribution in https://github.com/BerriAI/litellm/pull/41444
- @clonylu made their first contribution in https://github.com/BerriAI/litellm/pull/41203
- @zoroyihan7 made their first contribution in https://github.com/BerriAI/litellm/pull/40243
- @adssoccer1 made their first contribution in https://github.com/BerriAI/litellm/pull/40399
- @gaurav-pandey-zocdoc made their first contribution in https://github.com/BerriAI/litellm/pull/39102
- @abhirup7 made their first contribution in https://github.com/BerriAI/litellm/pull/40147

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.102.0...v1.103.0

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.102.1
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.102.1/cosign.pub \
  ghcr.io/berriai/litellm:v1.102.1
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(anthropic): backport #42152 and #42288 to stable/1.102.x for v1.102.1 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42538
- feat(typesafe): backport the jev change set to stable/1.102.x for v1.102.1 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42595
- chore(release): backport #42388 and #41462 to stable/1.102.x by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/42618

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.102.0...v1.102.1

## Verify Docker Image Signature

All LiteLLM Docker images are signed with [cosign](https://docs.sigstore.dev/cosign/overview/). Every release is signed
with the same key introduced in
[commit `0112e53`](https://github.com/BerriAI/litellm/commit/0112e53046018d726492c814b3644b7d376029d0).

**Verify using the pinned commit hash (recommended):**

A commit hash is cryptographically immutable, so this is the strongest way to ensure you are using the original signing
key:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/0112e53046018d726492c814b3644b7d376029d0/cosign.pub \
  ghcr.io/berriai/litellm:v1.101.0
```

**Verify using the release tag (convenience):**

Tags are protected in this repository and resolve to the same key. This option is easier to read but relies on tag
protection rules:

```bash
cosign verify \
  --key https://raw.githubusercontent.com/BerriAI/litellm/v1.101.0/cosign.pub \
  ghcr.io/berriai/litellm:v1.101.0
```

Expected output:

```
The following checks were performed on each of these signatures:
  - The cosign claims were validated
  - The signatures were verified against the specified public key
```

---

## What's Changed

- fix(proxy): emit timing headers and overhead for /v1/messages and /v1/responses by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38840
- fix(tests): derive the no-cache-read-rate savings baseline from the model map by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38863
- chore(typing): clear Any seams across 47 files, ratchet basedpyright ceilings -3,302 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/37778
- chore(typing): clear 1.2k basedpyright Any errors across 16 hotspot files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/36722
- feat(bedrock): honor streaming buffer/sampling config for unbuffered post_call scans by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38722
- feat(cli): set ENABLE_TOOL_SEARCH=true for lite claude by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38942
- fix(proxy): deliver budget alerts on webhook-only alerting and accept ALERTING_WEBHOOK_URL by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38441
- docs(claude.md): require tests to check behavior, not code structure by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38772
- chore(newrelic): cover static default_team_settings per-team routing by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38857
- fix: update stale source URLs and deprecation dates in model cost map by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38801
- feat(ci): close duplicate issues after a 3-day grace period by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/38381
- docs(proxy): clarify spend semantics on /v2/user/info and /user/daily/activity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38883
- fix(guardrails): configure Prompt Security file timeout policy by @davida-ps in
  https://github.com/BerriAI/litellm/pull/38083
- fix(bedrock): stop duplicating Converse config blocks inside inferenceConfig by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38993
- fix(guardrails): exclude images from HiddenLayer v1 scans by @Ashton-Sidhu in
  https://github.com/BerriAI/litellm/pull/29210
- feat(spend_tracking): persist router metadata in spend logs for internal router models by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39001
- fix(vertex_ai): graft default vertex path when api_base has a version-only path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38986
- fix(proxy): allow unblocking customers via /customer/update by @cat0825 in
  https://github.com/BerriAI/litellm/pull/34696
- feat(openai): support workload identity federation (OIDC token exchange) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38995
- fix(otel): emit cache token counts on OTel v2 LLM spans by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38716
- feat(proxy): add /v1/responses/input_tokens token counting endpoint by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38997
- fix(docker): bump wolfi-base for glibc 2.44 and pin apk python to 3.13 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38917
- fix(docker): bump wolfi-base for glibc 2.44 and pin apk python to 3.13 in migrations image by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38973
- feat(friendli): add zai-org/GLM-5.3-Flash model pricing by @Lee-Si-Yoon in
  https://github.com/BerriAI/litellm/pull/38880
- chore(techdebt): clear fresh debt from the 2026-08-29 and 2026-08-30 windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38884
- fix(bedrock): surface Nova Sonic user transcripts, speech events, and usage in realtime API by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38597
- fix(guardrails): carry Anthropic url image sources through to guardrails by @samtsai15 in
  https://github.com/BerriAI/litellm/pull/38940
- feat(friendli): add zai-org/GLM-5.3 model pricing by @Lee-Si-Yoon in https://github.com/BerriAI/litellm/pull/38881
- fix(router): apply model renames to the in-memory deployment list by @yatishgoel in
  https://github.com/BerriAI/litellm/pull/38479
- test(e2e): cover SCIM token creation and SCIM API auth in the Admin UI suite by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39027
- feat(gigachat): add native API passthrough routes with spend logging by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38913
- feat(gigachat): add passthrough gigachat route by @KnyazSh in https://github.com/BerriAI/litellm/pull/25886
- feat(complexity-router): add classification_mode to skip classifier on continuation turns by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38861
- fix(proxy): preserve model table columns on master key rotation by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38878
- fix(speech): stop forwarding response_format as a chat param for Gemini TTS by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38819
- fix(proxy): return 200 from /model/block and /model/unblock instead of 500 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38873
- feat(complexity_router): escalate oversized prompts to a tier that fits before dispatch by @tin-berri in
  https://github.com/BerriAI/litellm/pull/38844
- feat(shadow_eval): target teams and users so JWT-auth traffic can be evaluated by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39015
- fix(anthropic_messages): drain upstream in a detached pump so client … by @nuernber in
  https://github.com/BerriAI/litellm/pull/36008
- refactor(proxy): bound the budget window seed by time instead of request ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/38851
- fix(proxy): ship psycopg so partitioned SpendLogs detection actually runs by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/38994
- test(e2e): assert user-observable behavior instead of DOM structure by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39016
- build(rust): configure native extension profiles by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39020
- fix(ui): keep litellm_credential_name from LiteLLM Params JSON when no credential is selected by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39005
- Revert "fix(ui): keep litellm_credential_name from LiteLLM Params JSON when no credential is selected" by
  @yassin-berriai in https://github.com/BerriAI/litellm/pull/39046
- fix(auth): quiet malformed virtual key rejections to stdout by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38838
- fix(proxy): wire team-level logging callbacks into passthrough endpoints by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/38979
- feat(complexity_router): opt-in modality-based capability routing for image requests by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39032
- fix(ui): let the auto-router scoring tier list follow the theme by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39040
- feat(ui): auto-router controls for context-window escalation by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39054
- fix(redis): coerce env var string types and fix param discovery through decorator wrappers by @koladefaj in
  https://github.com/BerriAI/litellm/pull/30644
- feat(key management): show budget window usage on /key/info by @Thijmen in
  https://github.com/BerriAI/litellm/pull/37044
- fix(websearch): reject invalid explicit search tool selections by @georgeatparallel in
  https://github.com/BerriAI/litellm/pull/38113
- feat(shadow_eval): compare several auto-routers on one job's sampled traffic by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39028
- fix(speech): honor pcm/wav response_format for Gemini TTS and reject unsupported containers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38868
- fix(proxy): match /v1/audio/speech content-type to the returned audio format by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38798
- test(e2e): drop the two mgmt registry cells no shared-proxy test can cover by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39055
- feat(ui): one classification frequency picker for complexity auto-routers by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39042
- test(e2e/ui): automate 8 manual QA checklist flows by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39025
- fix(key_management): allow non-admin key_type preset transitions on /key/update by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39051
- chore(typing): clear 1.1k basedpyright Any errors across 53 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38796
- fix(openai): forward reasoning_effort for unknown model aliases instead of failing closed by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39065
- test(e2e-ui): poll credential availability before Test Connect to deflake multi-instance runs by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39073
- feat(ui): modality routing toggle on the auto-router create and edit forms by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39059
- fix(proxy): include litellm_model_table in GET /v2/team/list by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39045
- fix(bedrock): mask signed request headers in guardrail debug log by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39044
- fix(bedrock): forward aws_external_id in files and batches credential loading by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39066
- fix(mcp): persist alias MCP grants verbatim instead of rewriting to local server ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39119
- fix(responses): json-encode object tool call arguments in the chat completions bridge by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35417
- fix(cost): bill OCR annotation pages via annotation_cost_per_page by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38985
- fix(policy_engine): restore request guardrails list after pipeline allow by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39038
- fix(embeddings): omit encoding_format when the client omits it on OpenAI-compatible calls by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38774
- test: deflake MCP registry state, savings cost map, and MCP identity env reload tests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38891
- feat(helm): add Argo CD PreSync hook and rollout strategy knobs to the componentized chart by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39112
- fix(registry): veo 3.1 pricing tiers + roll up open registry PRs (glm-5.2, Qwen3.8-Flash, gemma-4-31b, scribe_v2,
  fireworks/databricks deepseek v4) + deprecation dates by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38990
- test(ui): budget DOM-structure assertions in dashboard tests by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39082
- test(ui): assert DataTable behavior instead of DOM structure by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39084
- test(ui): query the screen instead of the render result by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39085
- fix(ui): stop checkboxes stretching to the full width of a form field by @yatishgoel in
  https://github.com/BerriAI/litellm/pull/39108
- chore: bump litellm-enterprise 0.1.62 -> 0.1.63, litellm-proxy-extras 0.4.91 -> 0.4.92, litellm 1.100.0 -> 1.101.0 by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/39140
- revert: restore search tool fallback when no router is configured by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39146
- test(websearch): register configured search tool in pre-request hook test by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39074
- feat(proxy): default to the v2 migration resolver, keep v1 as an opt-out by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/31125
- build(deps): bump browserslist to 4.28.8 to clear osv-scan by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39142
- fix(ui): render the skill detail page with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39130
- feat: add Azure AI DeepSeek V4 Flash 0731 pricing by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39023
- fix(streaming): keep response id stable across streamed chunks by @Timik232 in
  https://github.com/BerriAI/litellm/pull/38106
- test(e2e/ui): cover the Budgets page create, edit and delete flows by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39052
- feat(dashscope): add QwenCloud and Qwen AI Platform provider aliases by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39149
- fix(bedrock): forward native structured outputs on Invoke instead of silently inlining the schema by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39070
- test(e2e/ui): cover creating, testing and deleting a guardrail by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39053
- refactor(types): replace Any with precise types across 73 modules by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39104
- feat(models): add Claude Fable 5.1 across Anthropic, Bedrock, Vertex AI, and Azure AI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39148
- feat(guardrails): add Alice guardrail by @seanyasno-af in https://github.com/BerriAI/litellm/pull/38898
- test(e2e/ui): cover the Logs page filter drawer by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39056
- test(e2e/ui): stop the suite failing on things that are not regressions by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39063
- test(e2e/ui): cover the team Settings tab by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39058
- test(e2e/ui): cover the Usage page activity tabs by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39061
- fix(ui): render the guardrail garden detail page with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39131
- fix(responses): tool call id shape breaks gpt-5 -> claude fallback conversations by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39144
- fix(openai): drop tool_choice when request has no tools on chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39147
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39141
- test(ui): pick select options by role instead of by text by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39175
- feat(cost): support time-based off-peak pricing in cost calculation by @Srivatsa03 in
  https://github.com/BerriAI/litellm/pull/31725
- fix(openai): flatten top-level tool schema combinators on chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38839
- fix(s3): bound s3 object keys and download filenames for long Responses API ids by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39164
- revert: default the proxy back to the v1 migration resolver by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39178
- fix(prometheus): bound requested_model label cardinality on client failure paths by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39136
- feat(ui): add search to the Agent Hub tab and admin agents table by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39155
- fix(anthropic): fix response_format for claude-fable-5-1 on Vertex AI and Bedrock by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39184
- fix: keep litellm_credential_name from LiteLLM Params JSON and gate stored credential attach to proxy admins by
  @yassin-berriai in https://github.com/BerriAI/litellm/pull/39047
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39186
- test: exempt MockTransport request-shape embedding tests from VCR replay by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39185
- fix(ui): render the logs Tools panel with theme tokens by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39129
- fix(proxy): default max_idle_connection_lifetime to 60s on DB URLs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39134
- fix(mcp): follow tools/list pagination from upstream servers by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39172
- fix(proxy): resolve router model aliases in /utils/supported_openai_params by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39000
- fix(azure): flatten top-level tool schema combinators on Azure chat completions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38870
- fix(bedrock): route streamed responses-API output through the unified guardrail by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38734
- fix(ui): hide model write affordances from view-only admin sessions by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38872
- fix(cli): quote the Claude Code apiKeyHelper for cmd.exe on Windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39174
- fix(logging): guarantee max_parallel_requests slot release when streaming logging fails by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39093
- feat(alerting): slack alerts for per-user daily/monthly spend thresholds and spend anomaly detection by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38438
- fix(docker): add public Wolfi apk repo to runtime image by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39033
- fix(router): keep order fallback on the requested order level by @emerzon in
  https://github.com/BerriAI/litellm/pull/38969
- test(e2e): cover retry-on-timeout and the context-window fallback by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39197
- fix(budget): reject known estimates over remaining budget under fail_closed_budget_enforcement by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39214
- fix: stop a cleared Team field from blocking personal key creation by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39206
- test: record each e2e test's source location in the JUnit report by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39209
- feat(router): fall back on anthropic safeguard refusals on /v1/messages by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39157
- fix(proxy): report requested model on Anthropic streaming message_start by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35816
- fix(helm): reuse the generated master key Secret on helm upgrade by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39219
- fix(mcp): report per-server outcomes in aggregate REST tools/list by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39232
- fix(cost-map): retry transient boot fetch failures and recover config deployments dropped by a stale cost map by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39230
- perf(scim): resolve group members with one user table read per member by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39228
- fix(docker): install bedrock-realtime extra in monolith proxy images by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39223
- fix(aiohttp_transport): map transport-internal CancelledError to a retryable ConnectError by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39240
- fix(bedrock): gate Converse cachePoint emission on model prompt caching support by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39210
- fix(datadog_llm_obs): send tool calls, tool results and cache tokens in DD's own fields by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39222
- feat(prometheus): expose per-key and per-team rate limit allowed and used gauges by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39236
- feat(scim): add placeholder listing and merge so a shadowed account can be healed by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39231
- fix: normalize provider-specific cache token fields in OTel v2 usage by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39202
- fix: stop deployment default API key limits leaking into provider requests by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39211
- fix(proxy): keep passthrough logging metadata and model_info dicts when team callbacks are wired by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39216
- fix(guardrails): deliver modify_response block as valid SSE on streaming chat and Responses by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39036
- fix(search): forward search-tool params through the router, complete Parallel AI v1 param mapping by @jliounis in
  https://github.com/BerriAI/litellm/pull/37883
- fix(bedrock): stop Converse crashing on bearer-token auth without SigV4 credentials by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39166
- fix(docker): install saml extra in litellm-backend image by @ojensen-berri in
  https://github.com/BerriAI/litellm/pull/39291
- fix(guardrails): run apply_guardrail-only providers in logging_only mode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39297
- feat(gemini): day-0 pricing for gemini-3.8-flash by @mateo-berri in https://github.com/BerriAI/litellm/pull/39340
- fix(vertex): avoid duplicate DeepSeek OCR model namespace by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39194
- feat(streaming): carry final response cost on streamed usage by default by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39069
- fix(rerank): map provider errors with the resolved provider on sync and async paths by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39176
- test(e2e): read JUnit properties off the real collected pytest Item by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39246
- feat(proxy): configurable display_name for the Anthropic-shaped /v1/models listing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39238
- fix(helm): scale the classic chart's HPA out at the documented 60 percent CPU by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35975
- fix(gemini): return enabled thinking content by default by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39160
- fix: run access group key sync UPDATEs on the writer, not the read replica by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39128
- fix(models): registry audit 2026-09-01: openai realtime and long-context tiers, mistral aliases, voyage, xai,
  fireworks, together, scaleway, azure ai, govcloud, azure gov, cloudflare whisper, deprecation dates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39170
- fix: apply optional_pre_call_checks and reject unsupported router settings on /config/update by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39249
- fix(vector_stores): s3 vectors search router bypass + rag query config drop + ui error swallow by @michelligabriele in
  https://github.com/BerriAI/litellm/pull/34788
- fix(models): key Azure DeepSeek V4 Flash 0731 by its Foundry catalog id by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39341
- fix(deps): raise the tornado and pypdf floors for six new advisories by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39188
- fix(headroom): stop re-compressing retrieved CCR content in client tool loops by @QuantumBreakz in
  https://github.com/BerriAI/litellm/pull/38591
- feat(agentcore-a2a): derive runtime session id from A2A message.contextId by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39371
- fix(proxy): share per-model budget counters across replicas through the spend counter cache by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39375
- fix(proxy-extras): give prisma migrate deploy its own timeout budget by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39365
- fix(proxy): route container create and list through model_list deployments by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39220
- test(build): validate release wheel contracts by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39021
- refactor(rust): extract domain-neutral Python interop by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39026
- refactor(rust): standardize the core Error type by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39331
- fix(ui): preserve full AgentCore runtime ARN in agent edit form by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39382
- feat(ui): update OpenAI preset model tiers by @tin-berri in https://github.com/BerriAI/litellm/pull/39396
- fix(router): resolve realtime session model to routed deployment by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36811
- fix(security): restrict and validate file uploads at /v1/files and /upload/logo by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39379
- feat(auth): enforce configurable password policy and SSO-only login by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39381
- fix(agents): redact secret litellm_params fields from all /v1/agents responses by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39389
- fix(otel): stamp Langfuse root observation input and output from the request task by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39369
- fix(guardrails): track and tear down presidio sibling callbacks on delete and update by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39271
- fix(spend): keep every-deployment scope on gateway cache-injection marks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39241
- fix(proxy/db): keep prisma predicates from raising TypeError under a mocked prisma module by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39253
- fix(proxy): word database 503s by whether the fault is transient by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39256
- refactor(utils): remove the dead get_api_key provider-key resolver by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39260
- feat(mcp): semantic tool search for the native MCP Gateway by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39404
- fix(logging): redact credential query params from the uvicorn access log by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39293
- feat(model_prices): add meta/muse-spark-1.3 and its contributor tier by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39417
- refactor(core): move audio transcription into core by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39126
- fix(proxy): build coordination Redis from REDIS_* env vars unconditionally by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39410
- test: add interactive Rust Python parity harness by @ishaan-berri in https://github.com/BerriAI/litellm/pull/39419
- test(proxy): verify NO_DOCS/NO_REDOC/NO_OPENAPI restrict every doc surface by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39378
- test(bedrock): accept the router kwarg in the knowledge base search fake by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39420
- refactor(python-bridge): split routes and add shared function tracing by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39031
- fix(python-bridge): harden sync and async execution boundaries by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39332
- refactor(python-bridge): declare sync and async routes once by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39333
- feat(python): unify Rust opt-in and bridge policy by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39334
- feat(router): add heuristic v2 complexity routing by @tin-berri in https://github.com/BerriAI/litellm/pull/39276
- fix(anthropic): upgrade legacy thinking to adaptive on adaptive-only Claude models for chat, Bedrock Converse, Invoke,
  Vertex AI, and Databricks by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39159
- fix(proxy): mark session/SSO/SAML cookies Secure behind a TLS-terminating reverse proxy by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39391
- fix(bedrock): honor BEDROCK_MANTLE_API_BASE on bedrock/mantle messages and chat URLs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39364
- fix(bedrock): strip client_metadata from converse additionalModelRequestFields by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35967
- chore(techdebt): clear fresh debt from the 2026-08-31 and 2026-09-01 windows by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39091
- fix(mcp): cap tools preview and test-connection at the listing timeout and name the unreachable upstream by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38791
- fix(hosted_vllm): forward truncate_prompt_tokens on rerank requests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39363
- fix(messages): drop cache_control ttl on non-Anthropic /v1/messages passthrough by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39355
- fix(bedrock_mantle): carry per-request AWS credentials into chat completions SigV4 signing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39362
- feat(router): add a hybrid classifier that defers near tier boundaries by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39403
- fix: recover the v2 migration resolver from concurrent migrate deploy deadlocks by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39187
- fix(ollama_chat): stamp finish_reason tool_calls when tool calls streamed before the done chunk by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39010
- fix(router): route Claude Code subagents through session router by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39239
- fix(responses): keep namespace tools intact when a guardrail returns them unchanged by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39366
- fix(vector-store): resolve embedding credentials per request by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/38936
- test(e2e/ui): give the seeded users passwords that pass the default password policy by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39442
- fix(http_handler): honor HTTP(S)_PROXY / NO_PROXY when force_ipv4 uses the httpx transport by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39443
- fix(proxy): stop leaking internal exception details to clients by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/39380
- fix(guardrails): forward mode and streaming params to crowdstrike_aidr handler by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39317
- fix(mcp): gate the connect-time OBO pre-flight on the key's allowed servers by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39447
- fix(responses): keep provider response headers in streaming logging callbacks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38131
- fix(mcp): fence an outbound-token write against an overlapping invalidation by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35398
- feat(cli): pre-fill the SSO verification code in the browser when the proxy allows it by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39428
- fix(ui): paginate request logs by session groups server-side by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39257
- feat(proxy): serve the auto-router preset catalog at runtime by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39412
- docs: define Rust Python harness structure by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39456
- fix(guardrails): apply PUT /guardrails/{id} to the serving worker immediately and reject invalid configs with 422 by
  @mateo-berri in https://github.com/BerriAI/litellm/pull/38877
- test(responses): expect the 404 OpenAI now returns for an unknown model by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39457
- fix(guardrails): skip streaming guardrail rounds that re-scan cleared output by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39386
- fix: keep litellm importable on Python 3.10 and guard 3.11-only typing imports in CI by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39448
- fix(proxy): keep SpendLogs and callback session ids in sync when the request has none by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39450
- feat(router): arm safeguard-refusal fallback on generic chains when no content-policy list exists by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39274
- feat(azure): support credential chain for storage by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39229
- chore(crowdstrike): expect the deduped end-of-stream scan in crowdstrike cadence test by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39467
- fix(model_armor): handle Anthropic Messages and Responses streams in post_call by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39181
- test: add OCR python-to-rust test parity ledger (WIP) by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/39434
- feat(complexity_router): opt-in modality override of a kept session-affinity pin by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39454
- feat(datadog_llm_obs): cost tag dimensions, router decision fields, reasoning token metric, redaction gating by
  @yucheng-berri in https://github.com/BerriAI/litellm/pull/39402
- test(rust-python-harness): wire existing e2e SDK tests into the matrix by @ishaan-berri in
  https://github.com/BerriAI/litellm/pull/39463
- fix(mcp): never exchange the LiteLLM virtual key as the upstream subject token by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39446
- test: add mistral ocr transformation parity coverage by @ishaan-berri in https://github.com/BerriAI/litellm/pull/39482
- test(vector-store): accept embedding_executor in the Bedrock KB hook fake handler by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39472
- refactor(s3_vectors): embed search queries through the shared vector store executor by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39474
- fix(xai): bill from the cost xAI reports instead of recomputing it (internal copy of #36281) by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39441
- feat(ui): add 1M context auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/39490
- fix(ui): stop the create team form resetting organization and models by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39476
- fix(ui): read the preset catalog at runtime in the dashboard tests by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39478
- fix(sso): resolve multi-valued role claims to the highest privilege role by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39480
- fix(guardrail): hide-secrets playground redaction and guardrail telemetry by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39398
- fix(test): drop the duplicate embedding_executor arg in the Bedrock KB fake handler by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39502
- fix(ui): keep Virtual Keys list state in the URL so it survives leaving the page by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39481
- fix(proxy): 404 a credential delete that matched nothing, and raise instead of return by @eeshsaxena in
  https://github.com/BerriAI/litellm/pull/36260
- fix(proxy-extras): only spend a migrate-deploy attempt when a pass made no progress by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39506
- feat(cli): enable Claude Code gateway model discovery by default in lite claude by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39445
- fix(docker): bump nginx runtime to 1.31.5-alpine3.24 and pin digest by @rakeshrepository in
  https://github.com/BerriAI/litellm/pull/39561
- fix: 1.99.0-rc2 UI bug batch (empty org on key create, session pagination, access group rename/delete) by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/39436
- feat(auto-router): support classifier reasoning effort by @moe-berri in https://github.com/BerriAI/litellm/pull/39372
- fix(ui): replace the key detail URL entry when a virtual key is rotated by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39471
- test(timeout): time out against the local fake endpoint instead of api.openai.com by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39583
- test(harness): add OCR parity with migration strategy runners by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/38765
- fix(databricks): strip thinking_blocks and reasoning_content from outbound messages by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39409
- test(ocr): record provider fixtures in the migration harness by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39425
- feat(ui): keyset-paginate request logs by session trace by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38794
- fix(proxy/db): translate libpq sslrootcert and verify-* into Prisma's strict TLS params by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39563
- fix(agents): keep the published agent in public_agent_groups by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39554
- fix(mcp): scope allow-all servers to virtual keys by @tin-berri in https://github.com/BerriAI/litellm/pull/39531
- fix(team): generate team IDs for blank input by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39571
- fix(bedrock_mantle): stop dropping the web_search tool on /v1/responses by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/35987
- chore: bump litellm-enterprise 0.1.63 -> 0.1.64, litellm-proxy-extras 0.4.92 -> 0.4.93 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39595
- fix(images): forward gpt-image supported params like background to OpenAI and Azure by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39525
- fix(proxy): return persisted team memberships from /user/new so first CLI login gets the default team by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39545
- fix(spend_tracking): add missing_session_id: omit to leave SpendLogs.session_id null without a client session by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39458
- fix: stop a cleared Organization field from failing key creation by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39316
- fix(ui): show MCP servers and agents inherited from access groups on team overview by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39215
- fix(proxy): expose configured mode for auto-router models by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39619
- fix(ui): aggregate session token usage in the logs table by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39598
- fix(cost): apply off_peak_pricing in the dashscope cost calculator by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39592
- test(bedrock): drop EOL cohere.command-r-plus-v1:0 from local_testing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39608
- fix(openai): default stream usage on PrivateLink and regional api.openai.com hosts by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39614
- fix(proxy): drop anthropic-beta on the Vertex passthrough count-tokens route by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39597
- fix(headroom): resolve CCR retrieval on streaming /v1/responses by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38808
- fix(openai): bridge gpt-5.4+ tool calls to /v1/responses on every api.openai.com host by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39587
- fix(router): pin JWT-authenticated callers by user id in deployment_affinity by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39594
- fix(cost): bill bedrock_mantle web search at $12 per 1k queries using Bedrock's reported count by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39610
- fix(azure_ai): don't reclassify Foundry deployments as azure provider by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38975
- fix(vector_stores): only list vector stores the caller was granted by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39612
- feat(models): add gpt-6-astra pricing and metadata by @mateo-berri in https://github.com/BerriAI/litellm/pull/39622
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39593
- feat(router): limit heuristic_v2 auto-routers to one without the auto_router license feature by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39468
- fix(ui): clear agents when updating team permissions by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39600
- fix(auto_router): bill the routing embedding to the caller's key and team by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39532
- test(router): cover get_configured_mode so router_code_coverage passes by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/39630
- fix: treat gpt-6 names as the gpt-5 request family in OpenAI and Azure configs by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39631
- fix(prompts): key the in-memory prompt registry by environment by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38440
- fix(ui): let the Internal Users search box match user_id as well as email by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39604
- test(responses): bound the background stream cancel e2e so an upstream stall skips fast by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39617
- fix(vertex): add the API version to versionless project routes on the Vertex passthrough by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39625
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39648
- fix(spend_tracking): key /v1/messages spend rows on the msg_ id the client received by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39511
- ci(rust): build and test the ai-gateway server feature by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39493
- ci(ui): run the UI build check through the image's ui-builder stage by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39496
- fix(proxy): parse numeric multipart fields on /v1/images/edits back into numbers by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39510
- fix(guardrails): remove the module-global translation mapping that leaked between tests by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39543
- feat(azure_ai): add grok-4.6 to the model cost map by @mateo-berri in https://github.com/BerriAI/litellm/pull/39426
- fix: attach vector store search_results when a guardrail is registered by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/38984
- fix(proxy): stop putting the literal string "None" in error payloads by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39521
- fix(router): keep retry breadcrumbs per request and out of the request snapshot by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39491
- fix(vector-stores): survive a failing vector store search in the chat completions hook by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39495
- fix(utils): redact credential kwargs from the set_verbose request line by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39526
- fix(bedrock): skip the SigV4 credential chain when a bearer token is configured by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39411
- fix(proxy-extras): kill the whole Prisma process group when a command times out by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39466
- fix(rag): forward the managed vector store's params to the search call by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39452
- fix(utils): redact credentials nested in extra_body on the verbose optional-params line by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39538
- fix(containers): pass upstream error status through and forward list pagination params by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39464
- fix(anthropic_messages): key bridged streaming spend rows on the streamed msg_ id by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39541
- fix(helm): render ingress-nginx compatible path types via ingress.controller by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39465
- fix(cache): use sync Redis batch reads by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39358
- fix(guardrails): rebuild the serving worker guardrail on PUT instead of patching it in place by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39243
- test(team-race): wait on pg_locks instead of a fixed sleep by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39611
- fix(agents): hide agents from non-admins who were never granted them by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39636
- fix(team_endpoints): stop partial /team/update from wiping team metadata by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36328
- test(router): cover configured mode lookup by @moe-berri in https://github.com/BerriAI/litellm/pull/39634
- fix(responses): encrypt the response id on every streamed event by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39534
- fix(mcp): resolve OAuth broker endpoints by server_id with IP access checks by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39432
- feat(proxy): enforce team isolation for provider-format batch ids and output files by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/33536
- fix(mcp): strip inbound auth scheme case-insensitively before token exchange by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39346
- fix(mcp): normalize a schemed authentication_token on the v2 and OpenAPI static paths by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39345
- fix(docker): match USE_DDTRACE case-insensitively and route build_from_pip through prod_entrypoint.sh by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39344
- perf(auth): skip object permission DB lookup when no vector stores requested by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39347
- fix(caching): don't trip redis circuit breaker on short timeout bursts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38999
- fix(access_groups): derive attached teams from the team table and reject unknown team ids by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39218
- test(router): drop duplicate get_configured_mode test failing ruff F811 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39659
- feat(cost): honor off_peak_pricing reasoning and cache-creation rates by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39635
- fix(openai): mint workload identity tokens for PrivateLink and regional api.openai.com hosts by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39652
- feat(ui): find rows by a pasted ID on keys, agents, memory, audit, and request logs by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39661
- test(proxy-extras): fake run_prisma instead of subprocess.run in the migrate deploy harness by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39669
- fix(scim): default-team fallback on create and keep memberships when PUT /Users has no groups by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39623
- fix(router): count tools and Anthropic system prompt in context-window pre-call check by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39663
- test(proxy-extras): repoint the migrate-deploy harness at the run_prisma seam by @mubashir1osmani in
  https://github.com/BerriAI/litellm/pull/39673
- perf(spend): group /spend/logs summary by day in Postgres instead of per-row Prisma group_by by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39351
- fix(proxy): apply default_vertex_config location before building the Vertex passthrough base URL by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39662
- fix(anthropic_endpoints): return Anthropic type:error envelope for /v1/messages errors by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39037
- feat(ui): configure auto-router session affinity TTL by @tin-berri in https://github.com/BerriAI/litellm/pull/39679
- perf(mcp): cache SSO identity assertion reads on the ID-JAG path by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39348
- test(e2e): match the Internal Users search placeholder shipped by #39604 by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39678
- fix(ui): scroll admin table rows inside the table instead of the page by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39684
- fix(router): evict stale global pattern_router entries on upsert/delete by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39664
- fix(caching): keep a node timeout from forcing a cluster-wide topology reinit on redis-py 8.x by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39349
- fix(logging): blocked requests no longer report guardrail_status=success in multi-guardrail configs by @yucheng-berri
  in https://github.com/BerriAI/litellm/pull/39596
- fix(snowflake): normalize Cortex Claude request shapes by @tin-berri in https://github.com/BerriAI/litellm/pull/39453
- feat(proxy): per-worker admission control that rejects excess requests with 503 by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39352
- fix(proxy): emit SSE keepalives on queue, rag, azure passthrough, usage chat and policy enrich streams by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39273
- fix(azure): restrict the storage credential chain to deployment identities by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39637
- fix(model_checks): drop wildcard routes like bedrock/* from /v1/models by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/31731
- fix(mcp): pre-flight the ID-JAG credential at the transport edge by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35392
- feat(caching): add semantic_cache_scope to isolate semantic cache hits per end user by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39590
- feat(ui): add one-click Auto Router setup by @moe-berri in https://github.com/BerriAI/litellm/pull/39693
- fix(ci): pin setup-uv to v10.0.1 by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39111
- refactor(tests): restructure rust python harness around strategy definitions by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39628
- test(ocr): complete Rust unit test parity by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39689
- feat: page the public model hub table off /public/v1/model_hub, keeping every filter by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39691
- refactor(rust): extract config crate by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39706
- feat(python): rename Rust rollout API by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/39704
- fix: restore Python compatibility and test 3.10 through 3.14 by @yujonglee-berri in
  https://github.com/BerriAI/litellm/pull/39399
- fix(spend-tracking): keep batch spend keys joinable after v1.99 provenance gate by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39568
- test: repair four chronically failing CI tests by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39770
- feat(team): report per-user spend within a team for JWT traffic by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39771
- feat(router): add classifier circuit breaker by @moe-berri in https://github.com/BerriAI/litellm/pull/39701
- ci: report every failing test in a job instead of stopping at the first by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39772
- test(caching): drive the redis stall burst off the clock, not asyncio.wait_for by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39773
- fix(ui): clamp server-paginated DataTable page index when rowCount shrinks by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39776
- feat(mcp): use x-mcp-<access_group>-* headers as default upstream credentials for group members by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39717
- fix(ui): paginate per-user usage with the shared server-side DataTable footer by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39682
- fix(proxy): log mid-stream /v1/messages failures as failures with partial usage by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39589
- fix(cost): honor off_peak_pricing in the fireworks_ai and perplexity cost calculators by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39632
- fix(organization): clear org budget limits when PATCH /organization/update sends null by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39670
- fix(organization): reject negative limits and unparseable budget_duration on PATCH /v2/organization by
  @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/39793
- feat(organization): expose PATCH /v2/organization/{organization_id} in the OpenAPI schema by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39794
- fix(auto-router): route 1M complex tier to GPT Sol by @tin-berri in https://github.com/BerriAI/litellm/pull/39797
- fix(bedrock_mantle): anchor MANTLE_HOST_RE so custom Mantle hosts are honored by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39361
- fix(health): probe test_connection with the credential the request names by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39801
- fix(router): bound auto-router classifier latency by @moe-berri in https://github.com/BerriAI/litellm/pull/39696
- fix(ui): accept any routing group name the backend accepts by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39807
- fix(model_prices): verified registry audit, Databricks Sep-2026 catalog, realtime image pricing, deprecation dates by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39388
- fix(jwt): invalidate JWT key mapping cache on /key/regenerate by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39808
- fix(complexity_router): fall back to a live peer when the decided tier model is fully cooled down by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39675
- feat(guardrails): roll up Bedrock guardrail cost per usage counter by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39196
- fix(auto_router): derive tier definitions in prompt editor by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39688
- fix(proxy): recognize opencode's bare x-session-id header for session affinity by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39802
- feat(cli): sync OpenCode models from /v1/models in lite opencode by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39789
- fix(spend-tracking): keep internal service-account key names readable in spend logs by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39572
- fix(anthropic): never carry cache_control on translated thinking blocks by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39815
- fix(responses/mcp): keep follow-up calls stateless when store=false by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/36575
- fix(router): resolve retry_policy by exception hierarchy, add ServiceUnavailableErrorRetries and DefaultRetries by
  @shivamrawat1 in https://github.com/BerriAI/litellm/pull/35853
- fix(headroom): bound the /v1/compress and /v1/retrieve calls with a timeout by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39527
- feat(vector_stores): add a MongoDB vector store provider for Atlas and self-managed deployments by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39811
- fix(fireworks_ai): resolve tool_choice and reasoning support for short model names by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39763
- fix(datadog_llm_obs): keep the guardrail audit record under message redaction by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39702
- fix(proxy): invalidate end-user spend counter and cache on budget reset (#39726) by @amasen02 in
  https://github.com/BerriAI/litellm/pull/39729
- fix(proxy): strip every TypedDict qualifier before numeric form-field detection by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39780
- fix(bedrock): stop sending toolConfig tool definitions to guardrails on passthrough converse by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39281
- feat(shadow_eval): judge tool-call turns instead of dropping or erroring on them by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39818
- feat(router): auto-escalate stalled complexity-router tasks by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39809
- fix(team_endpoints): let member_delete clear a team left on the user row by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/38703
- feat(cost-map): add azure/gpt-6-astra and azure/us/gpt-6-astra Foundry pricing by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39827
- feat(complexity_router): let the LLM classifier see request images by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39825
- feat(access-groups): resolve resource names on access group responses by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39822
- fix(datadog_llm_obs): keep guardrail_cost_by_unit on redacted spans by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39848
- test(store_model_in_db): assert the 400 contract in the unknown-model spend log test by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39842
- feat(cli): add `lite debug claude` session report and /debug-lite slash command by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39435
- test: deflake JWT tamper, fuzzy picker, tag routing, liveliness, redis stall burst, and pre-commit interrupt tests by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39306
- feat(otel): stamp litellm.request.route on the LLM call span by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39698
- feat(shadow_eval): scope a job to model groups, ANDed with its key, team, and user targets by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39828
- test(e2e/batches): assert Bedrock batch cancel and list in the lifecycle by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39847
- refactor: clear fresh tech debt from the last 24 hours (2026-09-03, 2026-09-04) by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39518
- refactor(typing): cut 1,397 Any errors across 183 backend files by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39461
- fix(responses): decode JSON-string tool schemas before sending to the provider by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39844
- feat(helm): render nodeSelector, tolerations, and affinity on the componentized chart migrations Job by @mateo-berri
  in https://github.com/BerriAI/litellm/pull/39843
- fix(mcp): let config.yaml MCP servers pin server_id by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39286
- feat(dashboard): configure classifier vision input by @tin-berri in https://github.com/BerriAI/litellm/pull/39840
- fix(batches): register ownership for every batch create path by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39810
- fix(proxy): gate the OpenAI websocket passthrough behind an explicit opt-in by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39841
- fix(ui): bring the inline-object lint budget back under its ceiling by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39856
- fix(realtime): relay the upstream websocket close to the client instead of hanging by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39851
- feat(router): meter auto-router tier and prompt customization against the auto_router license feature by @tin-berri in
  https://github.com/BerriAI/litellm/pull/39674
- fix(shadow_eval): size the judge output cap for a judge that reasons by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39817
- feat(organization): expose PATCH /v2/organization/{organization_id} in the OpenAPI spec by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39672
- fix(ui): make Admin UI table pagination honor the selected page size by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39680
- chore: bump litellm-enterprise 0.1.64 -> 0.1.65, litellm-proxy-extras 0.4.93 -> 0.4.94 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39912
- test(e2e): repair the wildcard readiness probe and the semantic auto-router spend assertion by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39804
- fix(guardrails): record guardrail information for undecorated custom apply_guardrail overrides by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39727
- feat(responses): honor supported_endpoints /v1/responses opt-in for OpenAI-compatible deployments by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39725
- fix(router): hold max_parallel_requests slot until streaming response is exhausted or closed by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39859
- fix(proxy): retry deadlocks and requeue spend logs on any DB write error by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39883
- fix(mcp): reject URL credentials for none auth by @tin-berri in https://github.com/BerriAI/litellm/pull/39926
- fix(hide-secrets): stop redacting benign identifiers by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39879
- perf(logging): scan large base64 payloads for log truncation off the event loop by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39890
- fix(proxy): make the invalid-model 403 path cheap under a burst of rejections by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39892
- test(e2e): cover Anthropic /chat/completions streaming and tool calls by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39916
- fix(router): coordinate async and sync failure handlers at remaining router call sites by @devin-ai-integration[bot]
  in https://github.com/BerriAI/litellm/pull/39887
- fix(cloudzero): infer daily batch schema from every row by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39871
- fix(cloudzero): preserve late resource tags by @yucheng-berri in https://github.com/BerriAI/litellm/pull/39873
- feat(ui): deep link guardrail detail with ?guardrail= on guardrails pages by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39930
- test: repair two CI tests broken by intentional changes by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39932
- feat(terraform/gcp): dependencies-only mode and bring-your-own-network for GKE by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39695
- test(e2e): cover Anthropic and OpenAI prompt caching, Cohere embeddings, and costed /openai chat passthrough by
  @yuneng-berri in https://github.com/BerriAI/litellm/pull/39920
- test(e2e): cover key spend reset, regenerate grace period, and the llm_api_routes grant by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39917
- test(e2e/ui): select 50 rows per page before asserting the Tags and Model Hub tables overflow by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39934
- feat(auto-router): decouple compression between the routing decision and the model call by @moe-berri in
  https://github.com/BerriAI/litellm/pull/39823
- feat(mcp): renew the stored SSO identity assertion behind ID-JAG by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35401
- feat(mcp): warn when an oauth2_id_jag server outruns the SSO provider's assertion capture by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35394
- perf: lazy-load SDK symbols so import litellm stays under 60 MB RSS by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39121
- test(e2e): cover presidio post_call, tool_permission, and weave logging cells by @yucheng-berri in
  https://github.com/BerriAI/litellm/pull/39279
- fix(ci): grant pull_requests write for release wheel reporter by @cursor[bot] in
  https://github.com/BerriAI/litellm/pull/39922
- feat(guardrails): add non-blocking flag() verdict to custom code guardrails by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39728
- feat(proxy): serve Prometheus /metrics from a separate process via --prometheus_metrics_port by
  @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/39889
- fix(mcp): scan and mask MCP tool call arguments in unified guardrails by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35142
- fix(proxy): reject ambiguous name or alias keys in mcp_tool_permissions on write by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39947
- test(e2e): stream a longer /v1/messages reply so the delta-count pin has margin by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39946
- feat(ui): show guardrail usage units and cost on the Guardrails Monitor by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39853
- fix(ui): show indirectly granted and name-keyed MCP servers in the tool matrix by @yassin-berriai in
  https://github.com/BerriAI/litellm/pull/35154
- test(e2e): prove Vertex context caching on the first cold call and on the spend row by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39938
- feat(ocr): add Cohere Parse support for cohere and azure_ai by @mateo-berri in
  https://github.com/BerriAI/litellm/pull/39862
- fix(proxy): keep guardrail cost in spend on cache hits by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39960
- test(e2e): judge /v1/messages streaming on the clock, not on the provider's delta count by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39953
- fix(ui): remove unreachable AI Hub dialog that put the session key in a URL by @ryan-crabbe-berri in
  https://github.com/BerriAI/litellm/pull/39968
- fix(ui): read Usage Total Requests tile from gateway request counts by @devin-ai-integration[bot] in
  https://github.com/BerriAI/litellm/pull/39963
- revert: perf: lazy-load SDK symbols so import litellm stays under 60 MB RSS (#39121) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39969
- chore: rebuild Admin UI bundle for the next release by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39959
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39849
- fix(docker): ship pymongo in the proxy images for the MongoDB vector store by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/39994
- feat: backport MongoDB sidecar to rc/1.101.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/40316
- feat(otel): backport tenant trace destinations to rc/1.101.0 (#39654) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40321
- chore(ui): backport dashboard dependencies to rc/1.101.0 (#40312) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40324
- feat(team): backport team admin callbacks to rc/1.101.0 (#37667) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40325
- fix(otel): backport auth spans and callback merge to rc/1.101.0 (#40335) by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40346
- fix(redis): backport Redis chaos fixes and load gate to rc/1.101.0 by @yuneng-berri in
  https://github.com/BerriAI/litellm/pull/40886

## New Contributors

- @cat0825 made their first contribution in https://github.com/BerriAI/litellm/pull/34696
- @samtsai15 made their first contribution in https://github.com/BerriAI/litellm/pull/38940
- @yatishgoel made their first contribution in https://github.com/BerriAI/litellm/pull/38479
- @koladefaj made their first contribution in https://github.com/BerriAI/litellm/pull/30644
- @georgeatparallel made their first contribution in https://github.com/BerriAI/litellm/pull/38113
- @Timik232 made their first contribution in https://github.com/BerriAI/litellm/pull/38106
- @seanyasno-af made their first contribution in https://github.com/BerriAI/litellm/pull/38898
- @jliounis made their first contribution in https://github.com/BerriAI/litellm/pull/37883
- @QuantumBreakz made their first contribution in https://github.com/BerriAI/litellm/pull/38591
- @eeshsaxena made their first contribution in https://github.com/BerriAI/litellm/pull/36260
- @rakeshrepository made their first contribution in https://github.com/BerriAI/litellm/pull/39561
- @amasen02 made their first contribution in https://github.com/BerriAI/litellm/pull/39729

**Full Changelog**: https://github.com/BerriAI/litellm/compare/v1.100.0...v1.101.0
