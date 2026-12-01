# 6. Template Padrão do Site

## 6.1 Observação

O Fire & Smoke Monitor é um sistema backend sem interface web. Este documento descreve a estrutura de arquivos e organização do projeto, que serve como "template" para futuras implementações de interface web.

## 6.2 Estrutura de Diretórios

### 6.2.1 Estrutura Atual do Projeto

```
trabfvcrm/
├── src/                          # Código-fonte da aplicação
│   └── app/                      # Módulo principal
│       ├── __init__.py
│       ├── main.py               # Ponto de entrada
│       ├── config.py             # Configuração
│       ├── video_source.py       # Captura de vídeo
│       ├── detector.py           # Detecção YOLOv8
│       ├── pipeline.py           # Pipeline de processamento
│       ├── alerts.py             # Sistema de alertas
│       ├── types.py              # Tipos de dados
│       ├── cli.py                # Interface CLI
│       ├── logging_utils.py      # Configuração de logs
│       └── annotator.py          # Anotação de imagens
│
├── models/                       # Modelos YOLOv8
│   ├── yolov8n.pt               # Modelo de detecção
│   └── README.md                 # Instruções de modelo
│
├── events/                       # Eventos detectados
│   ├── YYYYMMDD_HHMMSS_label.jpg # Imagens
│   └── YYYYMMDD_HHMMSS_label.json # Metadados
│
├── logs/                         # Logs do sistema
│   └── fire-monitor-YYYY-MM-DD.log
│
├── data/                         # Dados de teste
│   └── samples/                  # Vídeos de validação
│
├── scripts/                      # Scripts auxiliares
│   ├── validate.py               # Validação com vídeos
│   ├── test_camera.py            # Teste de câmera
│   ├── test_telegram.py          # Teste de Telegram
│   └── test_message_format.py    # Teste de formato
│
├── docs/                         # Documentação
│   ├── validation.md             # Guia de validação
│   ├── camera_troubleshooting.md  # Troubleshooting
│   └── correcoes_telegram_deteccao.md
│
├── Dockerfile                    # Imagem Docker
├── docker-compose.yml            # Orquestração Docker
├── .dockerignore                 # Arquivos ignorados no Docker
├── requirements.txt              # Dependências Python
├── .env                          # Configurações (não versionado)
├── env.example                   # Template de configuração
├── .gitignore                    # Arquivos ignorados no Git
├── README.md                     # Documentação principal
├── DOCKER_SETUP.md               # Guia Docker
└── CHECKLIST_DOCKER.md           # Checklist Docker
```

## 6.3 Organização de Arquivos

### 6.3.1 Código-Fonte (src/app/)

**Padrão de Nomenclatura**:
- Arquivos em minúsculas com underscore: `video_source.py`
- Classes em PascalCase: `VideoSource`, `YOLODetector`
- Funções em snake_case: `build_video_source()`

**Estrutura Modular**:
- Cada arquivo representa um módulo com responsabilidade única
- Imports organizados: stdlib → third-party → local
- Type hints em todas as funções públicas

### 6.3.2 Configuração

**Arquivos de Configuração**:
- `.env`: Configurações locais (não versionado)
- `env.example`: Template de configuração
- `config.py`: Validação e carregamento de configuração

**Padrão de Variáveis**:
- Prefixos por categoria: `CAMERA_`, `DETECTION_`, `ALERTS_`
- Nomes descritivos: `CAMERA_SOURCE`, `DETECTION_CONFIDENCE`
- Valores padrão quando aplicável

### 6.3.3 Dados

**Estrutura de Armazenamento**:
- `events/`: Eventos detectados (criado automaticamente)
- `logs/`: Logs do sistema (criado automaticamente)
- `models/`: Modelos YOLOv8 (deve conter yolov8n.pt)

**Nomenclatura de Arquivos de Evento**:
- Padrão: `YYYYMMDD_HHMMSS_label.jpg`
- Exemplo: `20251128_132542_fire.jpg`
- Metadados: `20251128_132542_fire.json`

## 6.4 Template para Interface Web (Futuro)

### 6.4.1 Estrutura Proposta

```
trabfvcrm/
├── web/                          # Interface web (futuro)
│   ├── static/                   # Arquivos estáticos
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   ├── templates/                # Templates HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── events.html
│   │   └── config.html
│   └── app.py                    # Aplicação Flask/FastAPI
│
├── api/                          # API REST (futuro)
│   ├── routes/
│   │   ├── events.py
│   │   ├── config.py
│   │   └── status.py
│   └── models/
│       └── schemas.py
```

### 6.4.2 Template HTML Base (Proposto)

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fire & Smoke Monitor</title>
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <header>
        <h1>Fire & Smoke Monitor</h1>
        <nav>
            <a href="/">Dashboard</a>
            <a href="/events">Eventos</a>
            <a href="/config">Configuração</a>
        </nav>
    </header>
    
    <main>
        {% block content %}{% endblock %}
    </main>
    
    <footer>
        <p>Fire & Smoke Monitor v1.0</p>
    </footer>
    
    <script src="/static/js/app.js"></script>
</body>
</html>
```

### 6.4.3 Template de Página de Eventos (Proposto)

```html
{% extends "base.html" %}

{% block content %}
<h2>Eventos Detectados</h2>

<div class="events-grid">
    {% for event in events %}
    <div class="event-card">
        <img src="/events/{{ event.image }}" alt="{{ event.label }}">
        <div class="event-info">
            <h3>{{ event.label|title }}</h3>
            <p>Data: {{ event.timestamp|date:"d/m/Y H:i:s" }}</p>
            <p>Confiança: {{ event.confidence|floatformat:2 }}</p>
        </div>
    </div>
    {% endfor %}
</div>
{% endblock %}
```

## 6.5 Padrões de Código

### 6.5.1 Python

**Style Guide**: PEP 8
- Indentação: 4 espaços
- Linha máxima: 100 caracteres
- Imports: organizados e agrupados
- Docstrings: Google style

**Exemplo**:
```python
def process_frame(frame: np.ndarray) -> List[RawDetection]:
    """
    Processa um frame e retorna detecções.
    
    Args:
        frame: Frame de vídeo como numpy array.
        
    Returns:
        Lista de detecções brutas encontradas.
    """
    # Implementação
    pass
```

### 6.5.2 Configuração

**Formato .env**:
```env
# Seção
VARIAVEL=valor
VARIAVEL_OPCIONAL=
```

**Validação**:
- Pydantic para validação de tipos
- Valores padrão quando não especificados
- Mensagens de erro claras

### 6.5.3 Logs

**Formato**:
```
YYYY-MM-DD HH:MM:SS.fff | LEVEL | module:function:line - Message
```

**Níveis**:
- DEBUG: Informações detalhadas
- INFO: Informações gerais
- WARNING: Avisos
- ERROR: Erros
- CRITICAL: Erros críticos

## 6.6 Convenções de Nomenclatura

### 6.6.1 Arquivos e Diretórios

- **Diretórios**: minúsculas, sem espaços
- **Arquivos Python**: `snake_case.py`
- **Arquivos de Config**: `.env`, `env.example`
- **Arquivos de Dados**: `YYYYMMDD_HHMMSS_label.ext`

### 6.6.2 Variáveis e Funções

- **Variáveis**: `snake_case`
- **Funções**: `snake_case()`
- **Constantes**: `UPPER_SNAKE_CASE`
- **Classes**: `PascalCase`

### 6.6.3 Configurações

- **Variáveis de Ambiente**: `UPPER_SNAKE_CASE`
- **Prefixo por Módulo**: `CAMERA_`, `DETECTION_`, `ALERTS_`

## 6.7 Estrutura de Documentação

### 6.7.1 README Principal

- Visão geral do projeto
- Instruções de instalação
- Configuração básica
- Links para documentação detalhada

### 6.7.2 Documentação Técnica

- Arquitetura
- API (quando aplicável)
- Guias de troubleshooting
- Exemplos de uso

### 6.7.3 Comentários no Código

- Docstrings em todas as funções públicas
- Comentários explicativos em lógica complexa
- Type hints para melhor legibilidade

## 6.8 Versionamento

### 6.8.1 Estrutura de Versão

- Formato: `MAJOR.MINOR.PATCH`
- Exemplo: `1.0.0`
- MAJOR: Mudanças incompatíveis
- MINOR: Novas funcionalidades compatíveis
- PATCH: Correções de bugs

### 6.8.2 Changelog

- Registro de mudanças por versão
- Categorias: Added, Changed, Fixed, Removed
- Data e autor das mudanças

## 6.9 Boas Práticas

### 6.9.1 Organização

- Separação clara de responsabilidades
- Módulos independentes quando possível
- Reutilização de código

### 6.9.2 Manutenibilidade

- Código legível e bem documentado
- Testes para funcionalidades críticas
- Logs informativos

### 6.9.3 Segurança

- Credenciais em arquivos separados
- Validação de entrada
- Sanitização de paths

## 6.10 Extensibilidade

A estrutura atual permite fácil extensão para:

- Interface web
- API REST
- Suporte a múltiplas câmeras
- Integração com outros sistemas
- Análise estatística
- Dashboard de monitoramento

