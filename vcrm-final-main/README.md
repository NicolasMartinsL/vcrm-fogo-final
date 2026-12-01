# 🔥 Fire & Smoke Monitor

Sistema de detecção automática de fogo e fumaça em tempo real utilizando visão computacional, com notificações via Telegram e suporte completo para Docker.

## 📋 Sobre o Projeto

O **Fire & Smoke Monitor** é uma solução de monitoramento inteligente que processa fluxos de vídeo em tempo real para identificar ocorrências de fogo e fumaça. Utilizando o modelo YOLOv8 para detecção de objetos, o sistema oferece alertas instantâneos via Telegram, armazenamento de eventos e suporte para múltiplas fontes de vídeo (câmeras IP, USB, arquivos de vídeo).

## 👥 Equipe

- **Nicolas Martins**
- **Marcelle Andrade**
- **Vinicius Assis**
- **João Henrique dos Santos**

## 👨‍🏫 Professor

- **Will Machado** - PUC Poços de Caldas

## 📝 Informações Acadêmicas

- **Instituição**: PUC Poços de Caldas - Ciência da Computação
- **Disciplina**: VCRM (Visão Computacional e Reconhecimento de Padrões)
- **Ano/Semestre**: 2025 - Semestre 2

## 🎥 Vídeo de Apresentação do Projeto

[Assista ao vídeo de apresentação](https://youtu.be/P2ORQD1mUoM)

### 🎯 Funcionalidades Principais

- ✅ **Detecção em Tempo Real**: Processamento contínuo de vídeo com modelo YOLOv8
- ✅ **Múltiplas Fontes de Vídeo**: Suporte para câmeras IP (RTSP/HTTP), USB e arquivos de vídeo
- ✅ **Alertas via Telegram**: Notificações instantâneas com imagens anotadas
- ✅ **Filtros Anti-Falso-Positivo**: Sistema robusto com filtros de confiança, área mínima e persistência
- ✅ **Armazenamento de Eventos**: Registro automático de detecções com imagens anotadas
- ✅ **Sistema de Logging**: Logs detalhados com rotação automática
- ✅ **Dockerizado**: Deploy simplificado com Docker e Docker Compose
- ✅ **Reconexão Automática**: Recuperação automática em caso de falha na fonte de vídeo

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**: Linguagem principal
- **YOLOv8 (Ultralytics)**: Modelo de detecção de objetos
- **OpenCV**: Processamento de vídeo e imagens
- **python-telegram-bot**: Integração com Telegram
- **Docker & Docker Compose**: Containerização
- **Pydantic**: Validação de configurações
- **Loguru**: Sistema de logging

## 📦 Pré-requisitos

- Python 3.8+ (se executar sem Docker)
- Docker e Docker Compose (recomendado)
- Conta no Telegram com bot criado ([Como criar um bot](https://core.telegram.org/bots/tutorial))
- Modelo YOLOv8 (`yolov8n.pt`) - já incluído no projeto

## 🚀 Instalação e Configuração

### Opção 1: Usando Docker (Recomendado)

1. **Clone o repositório**
   ```bash
   git clone <url-do-repositorio>
   cd ppc-cc-2025-2-p7-vcrm-projeto-calveludos1
   cd Codigo
   ```

2. **Configure as variáveis de ambiente**
   
   Crie um arquivo `.env` na pasta `Codigo/`:
   ```env
   # Fonte de vídeo (câmera IP, USB ou arquivo)
   CAMERA_SOURCE=http://192.168.1.1:4747/video
   # ou para arquivo: data/samples/fire1.mp4
   # ou para câmera USB: 0
   
   # Configurações do Telegram
   TELEGRAM_BOT_TOKEN=seu_token_aqui
   TELEGRAM_CHAT_ID=seu_chat_id_aqui
   
   # Configurações de detecção (opcional)
   DETECTION_CONFIDENCE_THRESHOLD=0.4
   DETECTION_MIN_AREA=2000
   DETECTION_PERSISTENCE_FRAMES=3
   
   # Configurações de alertas (opcional)
   ALERT_COOLDOWN_SECONDS=30
   CAMERA_NAME=Camera Principal
   ```

3. **Construa e execute o container**
   ```bash
   docker-compose build
   docker-compose up -d
   ```

4. **Visualize os logs**
   ```bash
   docker-compose logs -f
   ```

### Opção 2: Instalação Local

1. **Instale as dependências**
   ```bash
   cd Codigo
   pip install -r requirements.txt
   ```

2. **Configure o arquivo `.env`** (mesmo formato da Opção 1)

3. **Execute a aplicação**
   ```bash
   python -m src.app.main
   ```

## 📖 Como Usar

### Configurando a Fonte de Vídeo

O sistema suporta diferentes tipos de fontes de vídeo:

- **Câmera IP (HTTP/MJPEG)**: `http://192.168.1.1:4747/video`
- **Câmera IP (RTSP)**: `rtsp://usuario:senha@192.168.1.1:554/stream`
- **Câmera USB**: `0` (ou índice da câmera)
- **Arquivo de vídeo**: `data/samples/fire1.mp4`

### Configurando o Telegram

1. Crie um bot conversando com [@BotFather](https://t.me/botfather) no Telegram
2. Obtenha o token do bot
3. Obtenha seu Chat ID (use [@userinfobot](https://t.me/userinfobot))
4. Adicione as informações no arquivo `.env`

### Comandos Docker Úteis

```bash
# Iniciar aplicação
docker-compose up -d

# Parar aplicação
docker-compose stop

# Reiniciar aplicação
docker-compose restart

# Ver logs em tempo real
docker-compose logs -f

# Parar e remover containers
docker-compose down
```

## 📁 Estrutura do Projeto

```
ppc-cc-2025-2-p7-vcrm-projeto-calveludos1/
├── Codigo/                          # Código-fonte principal
│   ├── src/app/                     # Módulos da aplicação
│   │   ├── main.py                  # Ponto de entrada
│   │   ├── detector.py              # Detecção YOLOv8
│   │   ├── alerts.py                 # Gerenciamento de alertas
│   │   ├── pipeline.py              # Pipeline de processamento
│   │   ├── video_source.py          # Fontes de vídeo
│   │   └── config.py                # Configurações
│   ├── models/                      # Modelos YOLOv8
│   │   └── yolov8n.pt
│   ├── data/samples/                # Vídeos de exemplo
│   ├── Dockerfile                   # Imagem Docker
│   ├── docker-compose.yml           # Orquestração Docker
│   ├── requirements.txt             # Dependências Python
│   └── README_DOCKER.md             # Guia Docker detalhado
├── docs/                            # Documentação do projeto
│   ├── 2-Especificação do Projeto.md
│   ├── 5-Arquitetura da Solução.md
│   └── ...
└── README.md                         # Este arquivo
```

## 🔧 Configurações Avançadas

### Filtros de Detecção

- **Confiança Mínima**: Threshold de confiança do modelo (padrão: 0.4)
- **Área Mínima**: Área mínima em pixels para considerar detecção válida (padrão: 2000)
- **Persistência**: Número de frames consecutivos necessários para confirmar detecção (padrão: 3)

### Sistema de Alertas

- **Cooldown**: Tempo mínimo entre alertas em segundos (padrão: 30)
- **Formato de Mensagem**: Personalizável via código

## 📚 Documentação Adicional

- [Guia Docker Detalhado](Codigo/README_DOCKER.md)
- [Especificação do Projeto](docs/2-Especificação%20do%20Projeto.md)
- [Arquitetura da Solução](docs/5-Arquitetura%20da%20Solução.md)

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos.

---

**Desenvolvido com ❤️ pela equipe Calveludos**

