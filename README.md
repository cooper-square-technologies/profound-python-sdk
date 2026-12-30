# Profound

This library provides convenient access to the Profound REST API from Python.

The REST API documentation can be found on [docs.tryprofound.com](https://docs.tryprofound.com). The full API of this library can be found in [api.md](https://github.com/cooper-square-technologies/profound-python-sdk/blob/main/api.md).

<br />

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [API Reference](https://github.com/cooper-square-technologies/profound-python-sdk/blob/main/api.md)
- [Async](#async)
- [Streaming](#streaming)
- [Authentication](#authentication)
- [Environments](#environments)
- [Errors](#errors)
- [Client Options](#client-options)
- [Retries and Timeouts](#retries-and-timeouts)
- [Raw responses](#raw-responses)
- [Undocumented requests](#undocumented-requests)
- [Logging](#logging)
- [Requirements](#requirements)

<br />

## Installation

```sh
pip install profound
```

<br />

## Usage

```python
import os

from profound import Profound

client = Profound(
    api_key=os.environ.get("PROFOUND_API_KEY"),
)

category = client.organizations.categories.list()

print(category)
```

The examples in the following sections assume a `client` configured as shown above.

See the [API reference](https://github.com/cooper-square-technologies/profound-python-sdk/blob/main/api.md) for every available operation.

<br />

## Async

Every client has an `Async` counterpart (`AsyncProfound`) exposing the same resource tree with `await`.

```python
import asyncio

from profound import AsyncProfound


async def main() -> None:
    client = AsyncProfound()
    category = await client.organizations.categories.list()


asyncio.run(main())
```

The async client sends requests through httpx by default. To use aiohttp instead, install the `aiohttp` extra (`pip install 'profound[aiohttp]'`, quoted because shells such as zsh expand the brackets) and pass `http_client=DefaultAioHttpClient()` (`from profound import DefaultAioHttpClient`) to `AsyncProfound`.

<br />

## Streaming

Streaming endpoints return an async iterator that yields results as the server emits them.

```python
stream = client.prompts.stream_answers_v2(
    category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
    start_date="",
    end_date="",
)

for event in stream:
    print(event)
```

<br />

## Authentication

Pass credentials to the generated client constructor. Environment variables are read automatically when supported by the target runtime.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `api_key` | `str \| AuthTokenProvider \| None` | - | Credential for the APIKeyHeader scheme. Defaults to PROFOUND_API_KEY. |
| `access_token` | `str \| AuthTokenProvider \| None` | - | Credential for the BearerAuth scheme. Defaults to PROFOUND_ACCESS_TOKEN. |

Declared schemes:

- `APIKeyHeader` API key in header `X-API-Key`
- `BearerAuth` bearer token

<br />

## Environments

Without `environment`, `base_url` or the `PROFOUND_BASE_URL` environment variable, the client sends requests to the `production` environment. Pass `environment` to pick another, one of `production`, `development`:

```python
from profound import Profound

client = Profound(environment="development")
```

An explicit `base_url` takes precedence over `environment`. Passing `environment` while the `PROFOUND_BASE_URL` environment variable is set raises `ValueError` unless you also pass `base_url=None`.

<br />

## Errors

Non-success responses throw generated API errors. Error objects expose status, headers, response body, and request metadata where the target runtime supports it.

```python
from profound import APIStatusError

try:
    category = client.organizations.categories.list()
except APIStatusError as err:
    print(err.status_code, err.message)
    raise
```

Documented error statuses: `400`, `403`, `404`, `410`, `422`, `503`.

<br />

## Client Options

Configure the generated client by setting any of these options when you create it.

```python
from profound import Profound

client = Profound(
    timeout=60.0,
    max_retries=2,
)
```

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `api_key` | `str \| AuthTokenProvider \| None` | `os.environ.get("PROFOUND_API_KEY")` | Credential for the APIKeyHeader scheme. |
| `access_token` | `str \| AuthTokenProvider \| None` | `os.environ.get("PROFOUND_ACCESS_TOKEN")` | Credential for the BearerAuth scheme. |
| `base_url` | `str \| httpx.URL \| None` | - | Override the default API base URL. |
| `timeout` | `float \| Timeout \| None` | `60.0` | Maximum time in seconds to wait for a response before aborting a request. |
| `max_retries` | `int` | `2` | Number of retries for temporary failures. |
| `default_headers` | `Mapping[str, str \| Omit] \| None` | - | Headers sent with every request. `{"Authorization": Omit()}` sends every request without that credential header, matched in any case; a value a call sets still wins. |
| `default_query` | `Mapping[str, object] \| None` | - | Query parameters sent with every request. |

<br />

## Retries and Timeouts

Generated clients support request timeouts and retry temporary failures such as network errors, 408, 409, 429, and 5xx responses. Retry delays honor `Retry-After` headers when present. Tune the retry and timeout client options shown above, or override them per request.

<br />

## Raw responses

Prefix a call with `with_raw_response` to get the HTTP response alongside the parsed value. Its `parse()` returns what the ordinary call would have returned:

```python
response = client.with_raw_response.organizations.categories.list()
print(response.status_code, response.headers)
category = response.parse()
```

`with_streaming_response` returns the same response without reading its body first. Use it as a context manager, and read the body with `read()`, `iter_bytes()` or `parse()` inside the block.

<br />

## Undocumented requests

Every generated method takes `extra_headers`, `extra_query` and `extra_body`, which add headers, query parameters and body properties the document does not describe; values given there win over the method’s own. For an endpoint the SDK has no method for, call the client’s `get`, `post`, `put`, `patch` or `delete` with a path relative to the base URL and the type to parse the response into:

```python
import httpx

response = client.post(
    "/undocumented/endpoint",
    cast_to=httpx.Response,
    body={"name": "value"},
)
print(response.headers)
```

These calls go through the client’s authentication, retries and timeouts like any generated method. `cast_to=httpx.Response` returns the response unparsed; a model class from this package parses the body into it.

<br />

## Logging

- Set the `PROFOUND_LOG` environment variable to `info` or `debug` to enable HTTP logging.
- Logs are emitted through the standard `logging` module under the `profound` logger.
- Importing the SDK wraps the process's log record factory: records from the SDK, `httpx`, `httpcore`, `hpack` and `websockets` loggers have credential headers, credential query parameters and URL userinfo logged as `***`. A record factory installed later that does not chain to the previous one turns this off.

<br />

## Requirements

- Python 3.9 or newer

Powered by Scalar.
