# 3. Projeto de Interface

## 3.1 Visão Geral

O Fire & Smoke Monitor é um sistema backend sem interface gráfica tradicional. A interação com o usuário ocorre através de:
- Arquivo de configuração (`.env`)
- Linha de comando
- Notificações Telegram
- Arquivos de log

## 3.2 Interface de Configuração

### 3.2.1 Arquivo .env

Interface principal de configuração através de arquivo de texto:

```env
# Camera
CAMERA_SOURCE=http://192.168.1.8:4747/video
CAMERA_WIDTH=
CAMERA_HEIGHT=
CAMERA_FPS=
CAMERA_RECONNECT_ATTEMPTS=5
CAMERA_RECONNECT_BACKOFF=3.0

# Detection
DETECTION_WEIGHTS_PATH=models/yolov8n.pt
DETECTION_CONFIDENCE=0.4
DETECTION_IOU=0.5
DETECTION_MIN_AREA=2000
DETECTION_PERSISTENCE=3

# Alerts
ALERTS_ENABLED=true
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
ALERTS_COOLDOWN_SECONDS=30
ALERTS_PERSIST_EVENTS=true
ALERTS_EVENT_DIR=events

# Storage
STORAGE_LOG_DIR=logs
STORAGE_RETAIN_DAYS=7
```

**Características**:
- Formato simples e legível
- Comentários explicativos
- Valores padrão quando vazios
- Fácil de editar em qualquer editor de texto

### 3.2.2 Linha de Comando

Interface alternativa para overrides de configuração:

```bash
python -m src.app.main --source http://192.168.1.8:4747/video
```

**Opções disponíveis**:
- `--source`: Sobrescreve CAMERA_SOURCE
- `--env`: Especifica arquivo .env alternativo
- `--help`: Mostra ajuda

## 3.3 Interface de Notificações (Telegram)

### 3.3.1 Formato da Mensagem

**Estrutura**:
```
[Label] Detectado as [Hora] dia [Data] pela Camera [Nome]
```

**Exemplo**:
```
Fogo Detectado as 13:25:42 dia 28/11/2025 pela Camera DroidCam Video Feed
```

**Características**:
- Formato padronizado e legível
- Informações essenciais (tipo, hora, data, origem)
- Idioma português brasileiro
- Formatação consistente

### 3.3.2 Imagem Anexada

**Características**:
- Imagem do frame capturado no momento da detecção
- Bounding box desenhado na região detectada
- Label e confiança exibidos na imagem
- Formato JPEG para compatibilidade

**Exemplo visual**:
```
┌─────────────────────────┐
│                         │
│    [Bounding Box]      │
│    Fire: 0.85          │
│                         │
└─────────────────────────┘
```

## 3.4 Interface de Logs

### 3.4.1 Formato de Log

**Estrutura**:
```
YYYY-MM-DD HH:MM:SS.fff | LEVEL | module:function:line - Message
```

**Exemplo**:
```
2025-11-28 13:25:42.631 | INFO | __main__:bootstrap:28 - Config loaded from .env
2025-11-28 13:25:42.631 | INFO | __main__:bootstrap:29 - Video source configured as http://192.168.1.8:4747/video
2025-11-28 13:25:42.752 | INFO | __main__:bootstrap:36 - Monitoring started. Press Ctrl+C to stop.
```

**Níveis de Log**:
- **DEBUG**: Informações detalhadas para depuração
- **INFO**: Informações gerais de operação
- **WARNING**: Avisos de situações anômalas
- **ERROR**: Erros que não impedem execução
- **CRITICAL**: Erros críticos que podem parar o sistema

### 3.4.2 Localização dos Logs

- **Console**: Saída padrão em tempo real
- **Arquivo**: `logs/fire-monitor-YYYY-MM-DD.log`
- **Rotação**: Novo arquivo por dia
- **Retenção**: Configurável (padrão: 7 dias)

## 3.5 Interface de Armazenamento

### 3.5.1 Estrutura de Diretórios

```
projeto/
├── events/              # Eventos detectados
│   ├── 20251128_132542_fire.jpg
│   ├── 20251128_132542_fire.json
│   └── ...
├── logs/                # Logs do sistema
│   ├── fire-monitor-2025-11-28.log
│   └── ...
└── models/              # Modelos YOLOv8
    └── yolov8n.pt
```

### 3.5.2 Formato de Arquivos de Evento

**Imagem (`.jpg`)**:
- Frame capturado no momento da detecção
- Anotada com bounding box e label
- Formato JPEG

**Metadados (`.json`)**:
```json
{
  "label": "fire",
  "confidence": 0.85,
  "bbox": [10, 20, 100, 150],
  "timestamp": "2025-11-28T13:25:42.447166",
  "area": 5000,
  "metadata": {
    "source": "http://192.168.1.8:4747/video",
    "confidence": 0.85
  }
}
```

## 3.6 Interface de Status

### 3.6.1 Indicadores Visuais (Logs)

**Status de Inicialização**:
```
✅ Config loaded from .env
✅ Video source configured as [source]
✅ Loading YOLOv8 weights from models/yolov8n.pt
✅ Monitoring started. Press Ctrl+C to stop.
```

**Status de Detecção**:
```
INFO - Confirmed detection fire conf 0.85 area 5000
INFO - Event stored at events/20251128_132542_fire.jpg
INFO - Telegram alert delivered
```

**Status de Erro**:
```
ERROR - Unable to open source [source]
ERROR - Failed to send Telegram alert: [detalhes]
WARNING - Frame grab failed from [source]. Attempts left 4
```

## 3.7 Fluxo de Interação do Usuário

### 3.7.1 Configuração Inicial

```
1. Usuário cria arquivo .env
   └─> Define CAMERA_SOURCE, TELEGRAM_BOT_TOKEN, etc.

2. Usuário executa sistema
   └─> docker-compose up -d

3. Sistema valida configuração
   └─> Logs mostram status de inicialização

4. Sistema inicia monitoramento
   └─> Logs confirmam início
```

### 3.7.2 Durante Operação

```
1. Sistema detecta fogo/fumaça
   └─> Log: "Confirmed detection [label]"

2. Sistema salva evento
   └─> Arquivos criados em events/

3. Sistema envia alerta Telegram
   └─> Usuário recebe notificação

4. Usuário visualiza no Telegram
   └─> Mensagem + Imagem
```

## 3.8 Acessibilidade e Usabilidade

### 3.8.1 Facilidade de Uso

- **Configuração simples**: Arquivo .env com formato intuitivo
- **Documentação clara**: Comentários no arquivo de exemplo
- **Feedback imediato**: Logs mostram status em tempo real
- **Notificações claras**: Mensagens formatadas e informativas

### 3.8.2 Acessibilidade

- **Sem interface gráfica**: Funciona em servidores headless
- **Logs estruturados**: Fácil de processar e analisar
- **Formato padrão**: JSON para metadados, JPEG para imagens
- **Compatibilidade**: Funciona em Windows, Linux, macOS

## 3.9 Melhorias Futuras de Interface

- Dashboard web para visualização em tempo real
- Interface gráfica para configuração
- Gráficos de estatísticas de detecções
- Histórico de eventos com filtros
- Configuração remota via API REST

