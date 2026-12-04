---
og:description: "Call SecureLLM from code: the base URL, API key authentication, the OpenAI-, Anthropic- and Ollama-compatible endpoints, choosing a model and provider, tagging requests with an app name, errors, and curl and SDK examples."
myst:
  html_meta:
    description: "Call SecureLLM from code: the base URL, API key authentication, the OpenAI-, Anthropic- and Ollama-compatible endpoints, choosing a model and provider, tagging requests with an app name, errors, and curl and SDK examples."
---

# SecureLLM API Reference

SecureLLM is the gateway every model request on DKubeX goes through. Your scripts, tools and apps call
it with an API key, using the same request formats as the OpenAI, Anthropic and Ollama APIs. This page
lists the addresses, headers and endpoints you need.

To create a key, see
[Creating and Using API Keys in SecureLLM](../tutorials/end-to-end-workflows/llm-governing/creating-and-using-api-keys-in-securellm.md).

## Base URL

Replace `<dkubex-host>` with the address of your DKubeX platform.

| Use | Base URL |
|---|---|
| OpenAI-compatible clients and the Anthropic Messages API | `https://<dkubex-host>/securellm/v1` |
| Ollama-compatible clients (the `/api/...` endpoints) | `https://<dkubex-host>/securellm` |

## Authentication

Every request needs a SecureLLM API key. Create one on the **API Keys** page. Keys start with `sk-`.

Send the key in either header:

- `Authorization: Bearer <key>`
- `x-api-key: <key>`

## Endpoints

**OpenAI- and Anthropic-compatible**, under `https://<dkubex-host>/securellm`:

| Method and path | What it does |
|---|---|
| `GET /v1/models` | Lists the available models. |
| `POST /v1/chat/completions` | OpenAI chat completions. Streaming is supported. |
| `POST /v1/embeddings` | OpenAI embeddings. |
| `POST /v1/responses` | OpenAI Responses API. |
| `POST /v1/messages` | Anthropic Messages API. |
| `POST /v1/feedback` | Rates a response your key received. |

**Ollama-compatible**, under `https://<dkubex-host>/securellm`:

| Method and path | What it does |
|---|---|
| `POST /api/chat` | Ollama chat. |
| `POST /api/generate` | Ollama generate. |
| `POST /api/embed`, `POST /api/embeddings` | Ollama embeddings. |
| `GET /api/tags` | Lists the models, in Ollama's format. |
| `GET /api/version` | Returns the version, in Ollama's format. |
| `GET /api/usage/me` | Shows your own usage. |

## Choosing a model

Use a model ID from the **Models** page. Click the copy icon on a provider chip to copy it.

When more than one provider serves the same model, you can choose the provider in either of two ways:

- Put the provider in front of the model ID: `<provider>/<model>`. This is the form the copy icon on a
  provider chip gives you, for example `dkubex/qwen2-5-7b-instruct`.
- Send the provider name in an `x-provider` header.

## Tagging requests with an app name

To tag requests with the name of the app that sends them, add `/app/<name>` to the base URL:

- `https://<dkubex-host>/securellm/app/<name>/v1/...`
- `https://<dkubex-host>/securellm/app/<name>/api/...`

The name shows in the **App** column of the request history, and you can filter by it.

## Errors

Errors use the OpenAI error format.

| Status | Meaning |
|---|---|
| `400` "budget exceeded" | Your spend limit for the current period is used up. See [User Policies](../applications/securellm/admin-features.md#user-policies). |
| `403` | A guardrail blocked the request. |
| `502` "upstream provider error" | The provider failed without returning a status. |
| Other `4xx` and `5xx` | When the provider returns an error, SecureLLM passes on its status and message. |

## Examples

**curl**

```bash
export SECURELLM_URL=https://<dkubex-host>/securellm/v1
export SECURELLM_API_KEY=sk-...

# List the available models
curl -s "$SECURELLM_URL/models" -H "Authorization: Bearer $SECURELLM_API_KEY"

# Send a chat request
curl -s "$SECURELLM_URL/chat/completions" \
  -H "Authorization: Bearer $SECURELLM_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"<model ID from the Models page>","messages":[{"role":"user","content":"Hello"}]}'
```

**OpenAI Python SDK**

```python
from openai import OpenAI

client = OpenAI(base_url="https://<dkubex-host>/securellm/v1", api_key="sk-...")
```
