# Despliegue en Azure Container Apps

Requisitos: Azure CLI con `az login`, un proyecto de Azure AI Foundry con un modelo
desplegado y, opcionalmente, Application Insights y Azure AI Content Safety.

## 1. Probar el contenedor en tu máquina

```bash
docker build -t soporte-tienda .
docker run --rm -p 8000:8000 --env-file .env soporte-tienda
curl http://localhost:8000/salud
```

> Dentro del contenedor no está tu `az login`. Para probar el agente en local usa
> `uv run soporte-api`; en Azure, `DefaultAzureCredential` usa la identidad administrada.

## 2. Desplegar

```bash
RG=rg-soporte-tienda
APP=soporte-tienda
LOCATION=eastus2

az group create -n $RG -l $LOCATION
az containerapp up -n $APP -g $RG -l $LOCATION --source . \
  --ingress external --target-port 8000 \
  --env-vars FOUNDRY_PROJECT_ENDPOINT=<endpoint> FOUNDRY_MODEL=<despliegue> \
             APPLICATIONINSIGHTS_CONNECTION_STRING=<cadena>
```

## 3. Identidad administrada (sin claves)

```bash
az containerapp identity assign -n $APP -g $RG --system-assigned
PRINCIPAL=$(az containerapp show -n $APP -g $RG --query identity.principalId -o tsv)
az role assignment create --assignee $PRINCIPAL --role "Azure AI User" \
  --scope <id-del-recurso-de-foundry>
```

## 4. Probar en la nube

```bash
URL=$(az containerapp show -n $APP -g $RG --query properties.configuration.ingress.fqdn -o tsv)
curl https://$URL/salud
curl -X POST https://$URL/chat -H 'content-type: application/json' \
  -d '{"mensaje": "¿Cómo va mi pedido A1002?", "session_id": "ana"}'
```

## Lista de verificación

- [ ] `uv run pytest` pasa.
- [ ] `SOPORTE_EVAL_REAL=1 uv run pytest -m evaluacion_real` pasa con el modelo real.
- [ ] Sin secretos en la imagen: el modelo se usa con identidad administrada.
- [ ] Trazas visibles en Application Insights.
- [ ] Content Safety y Prompt Shields configurados (`CONTENT_SAFETY_*`).
- [ ] Alertas de costo y errores configuradas en Azure Monitor.
