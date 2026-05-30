# Roboflow Integration

## Intended model

Use a Roboflow image classification model with these classes:

- `clear`
- `low_light`
- `dusty_or_smoky`
- `critical_visibility`

The model may be custom trained or selected from Roboflow Universe if suitable.

## Required environment variables

```sh
export ROBOFLOW_API_KEY="your-key"
export ROBOFLOW_MODEL_ID="your-project-or-model-id"
export ROBOFLOW_MODEL_VERSION="1"
export ROBOFLOW_INFERENCE_URL="https://detect.roboflow.com"
```

No secrets are hardcoded. Missing values are reported clearly at startup.

## Hosted API behavior

`vision/src/roboflow_client.py` encodes each selected frame as JPEG and posts it to:

```txt
{ROBOFLOW_INFERENCE_URL}/{ROBOFLOW_MODEL_ID}/{ROBOFLOW_MODEL_VERSION}?api_key=...
```

`ROBOFLOW_INFERENCE_URL` may also contain `{model_id}` and `{model_version}` placeholders for custom gateways.

## Expected response

The client accepts common Roboflow classification response shapes, including `top`, `class`, dictionary predictions, or a predictions array with confidence values.
