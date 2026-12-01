# 🐳 Fire Monitor - Guia Docker Rápido

## Instalação Rápida (Nova Máquina)

### 1. Instalar Docker
- **Windows:** [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- **Linux:** `sudo apt-get install docker.io docker-compose`
- **Mac:** [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### 2. Preparar Arquivos

Copie estes arquivos/pastas para a nova máquina:
```
✅ Dockerfile
✅ docker-compose.yml
✅ requirements.txt
✅ src/ (pasta completa)
✅ models/yolov8n.pt (modelo YOLOv8)
✅ .env (arquivo de configuração)
```

### 3. Configurar .env

Crie o arquivo `.env` com:
```env
CAMERA_SOURCE=http://192.168.1.1:4747/video (ou para qualquer outro arquivo) data/samples/fire1.mp4 
TELEGRAM_BOT_TOKEN=seu_token
TELEGRAM_CHAT_ID=seu_chat_id
# ... outras configurações
```

### 4. Executar

```bash
# Construir imagem (primeira vez)
docker-compose build

# Iniciar aplicação
docker-compose up -d

# Ver logs
docker-compose logs -f
```

## Comandos Essenciais

```bash
docker-compose up -d      # Iniciar
docker-compose stop      # Parar
docker-compose restart   # Reiniciar
docker-compose logs -f    # Ver logs
docker-compose down       # Parar e remover
```

## Estrutura Mínima Necessária

```
projeto/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
├── src/
│   └── app/
│       └── [todos os arquivos .py]
└── models/
    └── yolov8n.pt
```

## ⚠️ Importante

- **Câmera IP:** Funciona automaticamente
- **Câmera USB (Linux):** Descomente `devices:` no docker-compose.yml
- **Modelo:** Deve estar em `models/yolov8n.pt`
- **.env:** Configure token e chat_id do Telegram


