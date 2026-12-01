# Sistema de Alerta de Fogo e Fumaça

Trabalho final de Visão Computacional (PUC Minas, Poços de Caldas): detecção de
fogo e fumaça com YOLOv8, alertas pelo Telegram e avaliação cruzada em três
datasets.

Aluno: Nicolas Martins Lorena. Professor: Will Ricardo dos Santos Machado.

## Conteúdo

| Caminho | O que é |
|---|---|
| `vcrm-final-main/Codigo/src` | Aplicativo (detector, filtros, alertas) |
| `vcrm-final-main/Codigo/experiments` | Preparação dos dados, treino e teste cruzado |
| `vcrm-final-main/Codigo/models` | Pesos treinados (`fire_smoke_dfire.pt`, `fire_smoke_indoor.pt`) |
| `resultados` | Métricas e matrizes das 9 combinações treino/teste |
| `runs` | Registros e gráficos dos treinamentos |
| `relatorio` | Relatório em LaTeX |
| `demo` | Vídeos e scripts da demonstração (ver `demo/ROTEIRO.md`) |

Os datasets, o ambiente virtual e o arquivo `.env` não estão no repositório.

## Como rodar (Windows)

Na raiz do repositório:

```powershell
python -m venv .venv
.venv\Scripts\pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
.venv\Scripts\pip install -r vcrm-final-main\Codigo\requirements.txt
```

Depois:

- `demo\configurar_telegram.cmd` cria o `.env` com o token do seu bot.
- `demo\COMPLETO_ensaiar_sem_telegram.cmd` roda a demonstração sem enviar mensagens.
- `demo\COMPLETO_gravar_com_telegram.cmd` roda a demonstração com alertas.

## Video demonstração
https://youtu.be/-KbpfUkMM0c

## Créditos


Vídeo de fumaça: Huangdan2060, "Smoke from a warehouse fire in Changsha, Hunan,
China", CC BY 3.0, Wikimedia Commons.
