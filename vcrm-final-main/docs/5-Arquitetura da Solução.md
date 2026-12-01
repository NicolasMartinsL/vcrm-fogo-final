# 5. Arquitetura da Solução

## 5.1 Visão Geral da Arquitetura

O Fire & Smoke Monitor segue uma **arquitetura modular em camadas**, onde cada componente tem responsabilidades bem definidas e comunica-se através de interfaces claras.

## 5.2 Diagrama de Arquitetura

```
┌─────────────────────────────────────────────────────────┐
│                    CAMADA DE ENTRADA                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │  Câmera USB  │  │  Câmera IP   │  │  Smartphone  │ │
│  │   (OpenCV)   │  │  (RTSP/HTTP) │  │   (App)      │ │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘ │
│         └──────────────────┼─────────────────┘          │
│                           │                            │
│                    VideoSource                          │
│              (Abstração de Captura)                     │
└───────────────────────────┼────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────┐
│                    CAMADA DE PROCESSAMENTO             │
│                           │                            │
│                    DetectionPipeline                    │
│  ┌──────────────────────────────────────────────┐    │
│  │  YOLODetector                                 │    │
│  │  - Carrega modelo YOLOv8                      │    │
│  │  - Executa inferência                         │    │
│  │  - Filtra classes (fire/smoke)                │    │
│  └──────────────────────────────────────────────┘    │
│                           │                            │
│  ┌──────────────────────────────────────────────┐    │
│  │  DetectionTracker                             │    │
│  │  - Persistência em múltiplos frames           │    │
│  │  - Redução de falsos positivos               │    │
│  └──────────────────────────────────────────────┘    │
└───────────────────────────┼────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────┐
│                    CAMADA DE ALERTAS                    │
│                           │                            │
│                    AlertManager                        │
│  ┌──────────────────────────────────────────────┐    │
│  │  EventStorage                                │    │
│  │  - Salva imagens anotadas                    │    │
│  │  - Salva metadados JSON                      │    │
│  └──────────────────────────────────────────────┘    │
│                           │                            │
│  ┌──────────────────────────────────────────────┐    │
│  │  TelegramNotifier                            │    │
│  │  - Envia mensagens                           │    │
│  │  - Anexa imagens                             │    │
│  └──────────────────────────────────────────────┘    │
└───────────────────────────┼────────────────────────────┘
                            │
┌───────────────────────────┼────────────────────────────┐
│                    CAMADA DE PERSISTÊNCIA              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   events/    │  │    logs/     │  │   models/   │ │
│  │  (Imagens +  │  │  (Logs de    │  │  (YOLOv8    │ │
│  │   JSON)      │  │   execução)  │  │   weights)  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## 5.3 Componentes Principais

### 5.3.1 Camada de Entrada

#### VideoSource
**Responsabilidade**: Abstrair diferentes fontes de vídeo

**Características**:
- Suporta USB, IP (RTSP/HTTP), arquivos
- Reconexão automática em caso de falha
- Configuração de resolução e FPS

**Interface**:
```python
class VideoSource:
    def open() -> None
    def iter_frames() -> Generator[Frame, None, None]
    def close() -> None
```

### 5.3.2 Camada de Processamento

#### YOLODetector
**Responsabilidade**: Executar detecção de objetos usando YOLOv8

**Características**:
- Carrega modelo pré-treinado
- Filtra apenas classes de fogo/fumaça
- Aplica threshold de confiança
- Filtra por área mínima

**Interface**:
```python
class YOLODetector:
    def infer(frame: np.ndarray) -> List[RawDetection]
```

#### DetectionTracker
**Responsabilidade**: Rastrear detecções em múltiplos frames

**Características**:
- Conta ocorrências consecutivas
- Confirma apenas detecções persistentes
- Reduz falsos positivos temporários

**Interface**:
```python
class DetectionTracker:
    def update(detections: List[RawDetection]) -> List[RawDetection]
```

#### DetectionPipeline
**Responsabilidade**: Orquestrar o fluxo de processamento

**Características**:
- Coordena captura → detecção → rastreamento
- Gera eventos confirmados
- Gerencia ciclo de vida dos componentes

**Interface**:
```python
class DetectionPipeline:
    def stream_events() -> Generator[DetectionEvent, None, None]
```

### 5.3.3 Camada de Alertas

#### EventStorage
**Responsabilidade**: Persistir eventos detectados

**Características**:
- Salva imagens anotadas
- Salva metadados em JSON
- Organização por timestamp

**Interface**:
```python
class EventStorage:
    def save(event: DetectionEvent) -> Optional[Path]
```

#### TelegramNotifier
**Responsabilidade**: Enviar alertas via Telegram

**Características**:
- Formata mensagens padronizadas
- Anexa imagens de detecção
- Tratamento de erros

**Interface**:
```python
class TelegramNotifier:
    def send(event: DetectionEvent, snapshot_path: Path) -> None
```

#### AlertManager
**Responsabilidade**: Gerenciar ciclo de vida de alertas

**Características**:
- Aplica cooldown entre alertas
- Coordena storage e notificação
- Filtra eventos duplicados

**Interface**:
```python
class AlertManager:
    def handle_event(event: DetectionEvent) -> bool
```

## 5.4 Fluxo de Dados

### 5.4.1 Fluxo Principal

```
1. VideoSource captura frame
   └─> Frame (numpy array + timestamp)

2. YOLODetector processa frame
   └─> List[RawDetection]

3. DetectionTracker filtra detecções
   └─> List[RawDetection] (confirmadas)

4. DetectionPipeline cria eventos
   └─> DetectionEvent

5. AlertManager processa evento
   ├─> EventStorage salva
   └─> TelegramNotifier envia
```

### 5.4.2 Fluxo de Configuração

```
.env file
   └─> load_config()
       └─> AppConfig (Pydantic)
           ├─> CameraConfig
           ├─> DetectionConfig
           ├─> AlertConfig
           └─> StorageConfig
```

## 5.5 Padrões de Design Utilizados

### 5.5.1 Factory Pattern
- `build_video_source()`: Cria instância de VideoSource baseada em configuração
- `load_config()`: Cria AppConfig a partir de variáveis de ambiente

### 5.5.2 Strategy Pattern
- Diferentes backends OpenCV para diferentes tipos de câmera
- Diferentes formatos de mensagem (futuro)

### 5.5.3 Observer Pattern
- Pipeline notifica AlertManager sobre eventos
- Sistema de logs observa eventos do sistema

### 5.5.4 Singleton Pattern
- Configuração global (AppConfig)
- Logger global (Loguru)

## 5.6 Estrutura de Dados

### 5.6.1 Frame
```python
@dataclass
class Frame:
    data: np.ndarray  # Imagem OpenCV
    timestamp: float   # Unix timestamp
```

### 5.6.2 RawDetection
```python
@dataclass
class RawDetection:
    label: str
    confidence: float
    bbox: Tuple[int, int, int, int]  # x1, y1, x2, y2
    area: int
```

### 5.6.3 DetectionEvent
```python
@dataclass
class DetectionEvent:
    label: str
    confidence: float
    bbox: Tuple[int, int, int, int]
    frame: np.ndarray
    timestamp: datetime
    area: int
    metadata: Dict[str, Any]
    snapshot_path: Optional[Path]
```

## 5.7 Tratamento de Erros

### 5.7.1 Níveis de Tratamento

1. **Reconexão Automática**: VideoSource tenta reconectar em caso de falha
2. **Logging de Erros**: Todos os erros são logados com contexto
3. **Graceful Degradation**: Sistema continua funcionando mesmo com falhas parciais
4. **Exceções Específicas**: VideoSourceError, ConfigError, etc.

### 5.7.2 Estratégias de Recuperação

- **Câmera desconectada**: Tentativas de reconexão com backoff exponencial
- **Telegram falha**: Log de erro, mas sistema continua monitorando
- **Modelo não encontrado**: Erro fatal na inicialização

## 5.8 Performance e Otimizações

### 5.8.1 Otimizações Implementadas

- **Buffer mínimo**: OpenCV com buffer size 1 para reduzir latência
- **Processamento assíncrono**: Telegram usa asyncio para não bloquear
- **Filtros em cascata**: Aplica filtros mais baratos primeiro
- **Lazy loading**: Modelo carregado apenas quando necessário

### 5.8.2 Considerações de Performance

- **GPU**: YOLOv8 pode usar GPU se disponível (CUDA)
- **CPU**: Processamento em CPU é suficiente para uso doméstico
- **Memória**: Frames processados e descartados imediatamente
- **Rede**: Telegram usa conexão assíncrona para não bloquear

## 5.9 Segurança

### 5.9.1 Medidas Implementadas

- **Tokens em .env**: Credenciais não commitadas no código
- **Validação de entrada**: Pydantic valida todas as configurações
- **Sanitização**: Paths validados antes de uso
- **Isolamento**: Docker isola aplicação do sistema host

### 5.9.2 Recomendações

- Não compartilhar arquivo .env
- Usar tokens com permissões mínimas
- Manter dependências atualizadas
- Monitorar logs para atividades suspeitas

## 5.10 Escalabilidade

### 5.10.1 Limitações Atuais

- Processa uma câmera por instância
- Processamento sequencial de frames
- Sem distribuição de carga

### 5.10.2 Possíveis Melhorias

- Suporte a múltiplas câmeras simultâneas
- Processamento paralelo de frames
- Distribuição em múltiplos containers
- Queue system para processamento assíncrono

## 5.11 Arquitetura de Deploy

### 5.11.1 Containerização

```
Docker Container
├── Python 3.8 Runtime
├── Dependências do Sistema (OpenCV, FFmpeg)
├── Dependências Python (requirements.txt)
├── Código da Aplicação (src/)
└── Modelos (models/)
```

### 5.11.2 Volumes

- `events/`: Eventos detectados (persistente)
- `logs/`: Logs do sistema (persistente)
- `models/`: Modelos YOLOv8 (read-only)

### 5.11.3 Rede

- `network_mode: host`: Para acessar câmeras IP na mesma rede
- Portas: Não expostas (comunicação apenas interna)

## 5.12 Diagrama de Sequência

```
User          VideoSource    YOLODetector    Tracker    AlertManager    Telegram
 │                 │              │            │            │              │
 │──start()───────>│              │            │            │              │
 │                 │──open()─────>│            │            │              │
 │                 │<──ready──────│            │            │              │
 │                 │              │            │            │              │
 │                 │──frame──────>│            │            │              │
 │                 │              │──infer()──>│            │              │
 │                 │              │<──dets─────│            │              │
 │                 │              │            │──update()─>│              │
 │                 │              │            │<──confirm──│              │
 │                 │              │            │            │──handle()───>│
 │                 │              │            │            │              │──send()
 │                 │              │            │            │              │<──ok
 │                 │              │            │            │<──success────│
 │<──notification──────────────────────────────────────────────────────────│
```

## 5.13 Considerações de Manutenibilidade

- **Código modular**: Fácil de modificar componentes isolados
- **Configuração externa**: Mudanças sem recompilar
- **Logs detalhados**: Facilita debugging
- **Documentação**: Código auto-documentado com docstrings
- **Type hints**: Facilita manutenção e IDE support

