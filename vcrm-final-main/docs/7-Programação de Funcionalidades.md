# 7. Programação de Funcionalidades

## 7.1 Visão Geral

Este documento descreve a implementação das funcionalidades principais do Fire & Smoke Monitor, detalhando a lógica de programação, algoritmos utilizados e decisões de implementação.

## 7.2 Funcionalidade 1: Captura de Vídeo

### 7.2.1 Objetivo

Implementar sistema flexível de captura de vídeo que suporte múltiplos tipos de fonte (USB, IP, RTSP, HTTP).

### 7.2.2 Implementação

**Arquivo**: `src/app/video_source.py`

**Classe Principal**: `VideoSource`

```python
class VideoSource:
    def __init__(self, source: str, ...):
        self.source = source
        self._capture: Optional[cv2.VideoCapture] = None
    
    def open(self) -> None:
        """Abre a fonte de vídeo com configurações apropriadas."""
        source = self._parse_source()
        
        # Detecção de tipo de stream
        if isinstance(source, str) and source.startswith(("rtsp://", "http://")):
            # Streams de rede: tenta FFMPEG primeiro
            cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG)
            if not cap.isOpened():
                cap = cv2.VideoCapture(source)
        else:
            # USB ou arquivo
            cap = cv2.VideoCapture(source)
        
        # Configurações de stream de rede
        if isinstance(source, str) and source.startswith(("rtsp://", "http://")):
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduz latência
        
        self._capture = cap
```

**Algoritmo de Reconexão**:
```python
def iter_frames(self) -> Generator[Frame, None, None]:
    attempts_left = self.reconnect_attempts
    
    while True:
        success, frame = self._capture.read()
        if success:
            attempts_left = self.reconnect_attempts
            yield Frame(data=frame, timestamp=time.time())
        else:
            attempts_left -= 1
            if attempts_left < 0:
                raise VideoSourceError("Max attempts exceeded")
            self._reconnect(attempts_left)
```

### 7.2.3 Decisões de Design

- **Abstração de fonte**: Uma única interface para diferentes tipos
- **Reconexão automática**: Tolerância a falhas temporárias
- **Backend adaptativo**: Tenta diferentes backends OpenCV automaticamente

## 7.3 Funcionalidade 2: Detecção YOLOv8

### 7.3.1 Objetivo

Integrar modelo YOLOv8 para detectar fogo e fumaça em frames de vídeo.

### 7.3.2 Implementação

**Arquivo**: `src/app/detector.py`

**Classe Principal**: `YOLODetector`

```python
class YOLODetector:
    def __init__(self, config: DetectionConfig):
        self.config = config
        self.model = YOLO(config.weights_path)
    
    def infer(self, frame: np.ndarray) -> List[RawDetection]:
        """Executa inferência e retorna apenas detecções de fogo/fumaça."""
        results = self.model(
            frame,
            conf=self.config.confidence,
            iou=self.config.iou,
            classes=self.config.classes,
            verbose=False,
        )
        
        detections = []
        valid_labels = {"fire", "smoke", "flame", "fogo", "fumaça"}
        
        for result in results:
            for box in result.boxes:
                label = result.names.get(int(box.cls), "unknown")
                
                # Filtro: apenas fogo e fumaça
                if not any(valid in label.lower() for valid in valid_labels):
                    continue
                
                # Filtro de área mínima
                bbox = self._extract_bbox(box)
                area = self._calculate_area(bbox)
                if area < self.config.min_area:
                    continue
                
                detections.append(RawDetection(...))
        
        return detections
```

### 7.3.3 Algoritmo de Filtragem

1. **Filtro de Classes**: Aceita apenas labels contendo "fire", "smoke", "flame", "fogo" ou "fumaça"
2. **Filtro de Confiança**: Aplicado pelo YOLOv8 (parâmetro `conf`)
3. **Filtro de Área**: Ignora detecções menores que `min_area` pixels

### 7.3.4 Decisões de Design

- **Filtro em cascata**: Aplica filtros mais baratos primeiro
- **Case-insensitive**: Aceita variações de capitalização
- **Extensível**: Fácil adicionar novos labels válidos

## 7.4 Funcionalidade 3: Rastreamento de Persistência

### 7.4.1 Objetivo

Reduzir falsos positivos exigindo que detecções apareçam em múltiplos frames consecutivos.

### 7.4.2 Implementação

**Classe**: `DetectionTracker`

```python
class DetectionTracker:
    def __init__(self, persistence: int):
        self.persistence = persistence
        self._counts: Dict[Tuple[str, int, int], int] = {}
    
    def update(self, detections: List[RawDetection]) -> List[RawDetection]:
        """Retorna apenas detecções que persistiram N frames."""
        confirmed = []
        seen_keys = set()
        
        for det in detections:
            key = det.key  # (label, cx//50, cy//50)
            seen_keys.add(key)
            self._counts[key] = self._counts.get(key, 0) + 1
            
            # Confirma se atingiu threshold
            if self._counts[key] >= self.persistence:
                confirmed.append(det)
        
        # Limpa contadores de detecções que desapareceram
        stale_keys = set(self._counts) - seen_keys
        for key in stale_keys:
            self._counts[key] -= 1
            if self._counts[key] <= 0:
                del self._counts[key]
        
        return confirmed
```

### 7.4.3 Algoritmo

1. **Chave de Rastreamento**: `(label, cx//50, cy//50)` - agrupa detecções próximas
2. **Contador**: Incrementa a cada frame onde detecção aparece
3. **Confirmação**: Apenas quando contador >= `persistence`
4. **Limpeza**: Decrementa contadores de detecções que desapareceram

### 7.4.4 Decisões de Design

- **Grid-based tracking**: Agrupa detecções próximas (tolerância de 50 pixels)
- **Decay automático**: Remove contadores de detecções antigas
- **Configurável**: Valor de persistência ajustável

## 7.5 Funcionalidade 4: Sistema de Alertas Telegram

### 7.5.1 Objetivo

Enviar notificações via Telegram quando fogo/fumaça for detectado.

### 7.5.2 Implementação

**Arquivo**: `src/app/alerts.py`

**Classe Principal**: `TelegramNotifier`

```python
class TelegramNotifier:
    def __init__(self, token: str, chat_id: str):
        self.bot = Bot(token)
        self.chat_id = str(chat_id)
    
    def send(self, event: DetectionEvent, snapshot_path: Optional[Path]):
        """Envia alerta via Telegram (wrapper síncrono para API assíncrona)."""
        # Formatação de mensagem
        hora = event.timestamp.strftime("%H:%M:%S")
        dia = event.timestamp.strftime("%d/%m/%Y")
        label_pt = self._format_label_pt(event.label)
        camera_name = self._get_camera_name(event.metadata.get("source", ""))
        
        caption = f"{label_pt} Detectado as {hora} dia {dia} pela Camera {camera_name}"
        
        # Execução assíncrona
        loop = self._get_or_create_loop()
        if snapshot_path and snapshot_path.exists():
            loop.run_until_complete(
                self._send_photo_async(snapshot_path, caption)
            )
        else:
            loop.run_until_complete(
                self._send_message_async(caption)
            )
    
    async def _send_photo_async(self, snapshot_path: Path, caption: str):
        with snapshot_path.open("rb") as img:
            await self.bot.send_photo(
                chat_id=self.chat_id,
                photo=img,
                caption=caption
            )
```

### 7.5.3 Algoritmo de Formatação

1. **Tradução**: Converte labels para português
2. **Formatação de Data**: Converte para formato brasileiro
3. **Nome da Câmera**: Extrai nome amigável da URL
4. **Mensagem**: Monta string formatada

### 7.5.4 Decisões de Design

- **Wrapper síncrono**: Facilita integração com código síncrono
- **Formatação padronizada**: Mensagens consistentes
- **Tratamento de erros**: Logs detalhados em caso de falha

## 7.6 Funcionalidade 5: Armazenamento de Eventos

### 7.6.1 Objetivo

Salvar imagens e metadados de eventos detectados para análise posterior.

### 7.6.2 Implementação

**Classe**: `EventStorage`

```python
class EventStorage:
    def save(self, event: DetectionEvent) -> Optional[Path]:
        """Salva evento como imagem anotada + JSON."""
        timestamp = event.timestamp.strftime("%Y%m%d_%H%M%S")
        slug = event.label.lower().replace(" ", "_")
        image_path = self.directory / f"{timestamp}_{slug}.jpg"
        meta_path = image_path.with_suffix(".json")
        
        # Anota imagem
        frame = event.frame.copy()
        x1, y1, x2, y2 = event.bbox
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
        label_text = f"{event.label}:{event.confidence:.2f}"
        cv2.putText(frame, label_text, (x1, max(20, y1-10)), ...)
        
        # Salva imagem
        cv2.imwrite(str(image_path), frame)
        
        # Salva metadados
        meta = {
            "label": event.label,
            "confidence": event.confidence,
            "bbox": event.bbox,
            "timestamp": event.timestamp.isoformat(),
            "area": event.area,
            "metadata": event.metadata,
        }
        meta_path.write_text(json.dumps(meta, indent=2))
        
        return image_path
```

### 7.6.3 Algoritmo

1. **Nomenclatura**: `YYYYMMDD_HHMMSS_label.jpg`
2. **Anotação**: Desenha bounding box e label na imagem
3. **Metadados**: Salva informações em JSON estruturado

## 7.7 Funcionalidade 6: Pipeline de Processamento

### 7.7.1 Objetivo

Orquestrar o fluxo completo: captura → detecção → rastreamento → alerta.

### 7.7.2 Implementação

**Arquivo**: `src/app/pipeline.py`

```python
class DetectionPipeline:
    def stream_events(self) -> Generator[DetectionEvent, None, None]:
        """Gera eventos confirmados continuamente."""
        with self.video_source as source:
            for frame in source.iter_frames():
                # Detecção
                detections = self.detector.infer(frame.data)
                
                # Rastreamento
                confirmed = self.tracker.update(detections)
                
                if not confirmed:
                    continue
                
                # Cria eventos
                for det in confirmed:
                    event = DetectionEvent(
                        label=det.label,
                        confidence=det.confidence,
                        bbox=det.bbox,
                        frame=frame.data.copy(),
                        timestamp=datetime.fromtimestamp(frame.timestamp),
                        area=det.area,
                        metadata={
                            "source": self.config.camera.source,
                            "confidence": det.confidence,
                        },
                    )
                    yield event
```

### 7.7.3 Fluxo de Execução

```
1. Abre fonte de vídeo
2. Loop infinito:
   a. Captura frame
   b. Executa detecção YOLOv8
   c. Filtra por classes válidas
   d. Aplica rastreamento de persistência
   e. Se confirmado, cria evento
   f. Yield evento para processamento externo
3. Fecha fonte ao sair
```

## 7.8 Funcionalidade 7: Sistema de Configuração

### 7.8.1 Objetivo

Carregar e validar configurações de forma type-safe.

### 7.8.2 Implementação

**Arquivo**: `src/app/config.py`

```python
class AppConfig(BaseModel):
    camera: CameraConfig
    detection: DetectionConfig
    alerts: AlertConfig
    storage: StorageConfig

def load_config(env_path: Union[str, Path] = ".env") -> ConfigResult:
    """Carrega configuração de arquivo .env."""
    env_file = Path(env_path)
    if env_file.exists():
        load_dotenv(env_file)
    
    raw_data = _build_data_dict()
    config = AppConfig.model_validate(raw_data)
    return ConfigResult(config=config, source=env_file)
```

### 7.8.3 Validação

- **Pydantic**: Validação automática de tipos
- **Valores padrão**: Definidos nas classes de configuração
- **Mensagens de erro**: Claras e informativas

## 7.9 Tratamento de Erros

### 7.9.1 Estratégias

1. **Reconexão**: VideoSource tenta reconectar automaticamente
2. **Logging**: Todos os erros são logados com contexto
3. **Graceful degradation**: Sistema continua mesmo com falhas parciais
4. **Exceções específicas**: `VideoSourceError`, etc.

### 7.9.2 Exemplo

```python
try:
    loop.run_until_complete(self._send_photo_async(...))
except Exception as exc:
    logger.error("Error sending Telegram message: {}", exc)
    logger.exception("Full traceback:")
    raise
```

## 7.10 Otimizações Implementadas

1. **Buffer mínimo**: `CAP_PROP_BUFFERSIZE=1` para reduzir latência
2. **Processamento assíncrono**: Telegram não bloqueia pipeline
3. **Filtros em cascata**: Filtros baratos primeiro
4. **Lazy loading**: Modelo carregado apenas quando necessário

## 7.11 Testes de Funcionalidades

### 7.11.1 Scripts de Teste

- `test_camera.py`: Testa conexão com câmera
- `test_telegram.py`: Testa envio de mensagens
- `test_message_format.py`: Valida formatação de mensagens
- `validate.py`: Validação completa com vídeos

### 7.11.2 Validação Manual

- Testes com vídeos reais de fogo/fumaça
- Testes com diferentes tipos de câmera
- Validação de performance e precisão

