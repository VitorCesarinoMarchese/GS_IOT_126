# Integração com Roboflow

## Modelo pretendido

Use um modelo de **classificação de imagem** no Roboflow com estas classes:

- `Fire`
- `Smoke`
- `None`
- `Smoke and Fire`

O modelo pode ser treinado especificamente para o projeto ou selecionado no Roboflow Universe, se houver uma opção adequada.

## Variáveis de ambiente obrigatórias

```sh
export ROBOFLOW_API_KEY="sua-chave"
export ROBOFLOW_MODEL_ID="seu-projeto-ou-modelo"
export ROBOFLOW_MODEL_VERSION="1"
export ROBOFLOW_INFERENCE_URL="https://detect.roboflow.com"
```

Nenhum segredo é hardcoded no código. Valores ausentes são informados claramente na inicialização.

## Funcionamento da API hospedada

`vision/src/roboflow_client.py` codifica cada frame selecionado como JPEG e faz um POST para:

```txt
{ROBOFLOW_INFERENCE_URL}/{ROBOFLOW_MODEL_ID}/{ROBOFLOW_MODEL_VERSION}?api_key=...
```

`ROBOFLOW_INFERENCE_URL` também pode conter placeholders `{model_id}` e `{model_version}` para gateways personalizados.

## Resposta esperada

O cliente aceita formatos comuns de resposta de classificação do Roboflow, incluindo `top`, `class`, dicionário de predictions ou array de predictions com valores de confiança.

O classificador normaliza variações simples de texto, como `fire`, `Smoke`, `smoke_and_fire` e `Smoke and Fire`.
