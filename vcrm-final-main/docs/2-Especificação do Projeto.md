# 2. Especificação do Projeto

## 2.1 Visão Geral

O Fire & Smoke Monitor é um sistema de detecção automática de fogo e fumaça que processa fluxos de vídeo em tempo real, identifica ocorrências através de visão computacional e notifica usuários via Telegram.

## 2.2 Requisitos Funcionais

### RF01 - Captura de Vídeo
- **Descrição**: O sistema deve ser capaz de capturar vídeo de diferentes fontes
- **Prioridade**: Alta
- **Critérios de Aceitação**:
  - Suporta câmeras USB (índices 0, 1, 2...)
  - Suporta câmeras IP via RTSP
  - Suporta câmeras IP via HTTP/MJPEG
  - Suporta smartphones via apps (DroidCam, IP Webcam)
  - Reconexão automática em caso de falha

### RF02 - Detecção de Fogo e Fumaça
- **Descrição**: O sistema deve detectar fogo e fumaça em frames de vídeo
- **Prioridade**: Alta
- **Critérios de Aceitação**:
  - Utiliza modelo YOLOv8 para detecção
  - Filtra apenas classes de fogo e fumaça
  - Aplica threshold de confiança configurável
  - Considera área mínima de detecção

### RF03 - Filtros Anti-Falso-Positivo
- **Descrição**: O sistema deve reduzir falsos positivos
- **Prioridade**: Alta
- **Critérios de Aceitação**:
  - Filtro de confiança mínima (padrão: 0.4)
  - Filtro de área mínima (padrão: 2000 pixels)
  - Persistência em múltiplos frames (padrão: 3 frames)
  - Cooldown entre alertas (padrão: 30 segundos)

### RF04 - Sistema de Alertas
- **Descrição**: O sistema deve enviar notificações via Telegram
- **Prioridade**: Alta
- **Critérios de Aceitação**:
  - Envia mensagem com timestamp formatado
  - Anexa imagem da detecção
  - Mensagem no formato: "Fogo/Fumaça Detectado as HH:MM:SS dia DD/MM/YYYY pela Camera [Nome]"
  - Respeita período de cooldown

### RF05 - Armazenamento de Eventos
- **Descrição**: O sistema deve armazenar eventos detectados
- **Prioridade**: Média
- **Critérios de Aceitação**:
  - Salva imagem anotada em `events/`
  - Salva metadados em JSON
  - Nome de arquivo com timestamp e label

### RF06 - Configuração via Arquivo
- **Descrição**: O sistema deve ser configurável via arquivo .env
- **Prioridade**: Média
- **Critérios de Aceitação**:
  - Lê configurações de `.env`
  - Valida parâmetros obrigatórios
  - Permite override via linha de comando

### RF07 - Sistema de Logs
- **Descrição**: O sistema deve gerar logs de execução
- **Prioridade**: Média
- **Critérios de Aceitação**:
  - Logs em arquivo e console
  - Rotação automática de logs
  - Retenção configurável (padrão: 7 dias)

## 2.3 Requisitos Não-Funcionais

### RNF01 - Performance
- **Descrição**: O sistema deve processar vídeo em tempo real
- **Métrica**: Processar pelo menos 10 FPS em hardware comum
- **Prioridade**: Alta

### RNF02 - Confiabilidade
- **Descrição**: O sistema deve ser estável e resistente a falhas
- **Métrica**: Uptime de 99% em execução contínua
- **Prioridade**: Alta

### RNF03 - Portabilidade
- **Descrição**: O sistema deve ser executável em diferentes plataformas
- **Métrica**: Funciona em Windows, Linux e macOS via Docker
- **Prioridade**: Alta

### RNF04 - Facilidade de Instalação
- **Descrição**: O sistema deve ser fácil de instalar e configurar
- **Métrica**: Instalação completa em menos de 30 minutos
- **Prioridade**: Média

### RNF05 - Manutenibilidade
- **Descrição**: O código deve ser bem estruturado e documentado
- **Métrica**: Código modular com separação de responsabilidades
- **Prioridade**: Média

## 2.4 Casos de Uso

### CU01 - Monitoramento Contínuo
**Ator**: Sistema  
**Pré-condições**: Sistema iniciado e câmera conectada  
**Fluxo Principal**:
1. Sistema captura frames continuamente
2. Processa cada frame com YOLOv8
3. Aplica filtros de detecção
4. Se detectar fogo/fumaça confirmado, armazena evento
5. Envia alerta via Telegram
6. Retorna ao passo 1

**Fluxo Alternativo**: Se câmera desconectar, tenta reconectar automaticamente

### CU02 - Configuração Inicial
**Ator**: Usuário  
**Pré-condições**: Docker instalado  
**Fluxo Principal**:
1. Usuário copia arquivos do projeto
2. Cria arquivo `.env` com configurações
3. Coloca modelo YOLOv8 em `models/`
4. Executa `docker-compose build`
5. Executa `docker-compose up -d`
6. Sistema inicia monitoramento

### CU03 - Recebimento de Alerta
**Ator**: Usuário (via Telegram)  
**Pré-condições**: Sistema detectou fogo/fumaça  
**Fluxo Principal**:
1. Sistema detecta fogo/fumaça
2. Confirma detecção (persistência)
3. Salva imagem e metadados
4. Envia mensagem no Telegram
5. Usuário recebe notificação
6. Usuário visualiza imagem da detecção

## 2.5 Regras de Negócio

### RN01 - Filtro de Classes
- Apenas detecções de "fire", "smoke", "flame", "fogo" ou "fumaça" são consideradas
- Outras classes detectadas pelo modelo são ignoradas

### RN02 - Persistência de Detecção
- Uma detecção deve aparecer em pelo menos N frames consecutivos para ser confirmada
- Valor padrão: 3 frames

### RN03 - Cooldown de Alertas
- Após enviar um alerta, o sistema aguarda X segundos antes de enviar outro
- Valor padrão: 30 segundos
- Evita spam de notificações

### RN04 - Área Mínima
- Detecções com área menor que X pixels são ignoradas
- Valor padrão: 2000 pixels
- Reduz falsos positivos de objetos pequenos

## 2.6 Interface com Usuário

### 2.6.1 Configuração
- Arquivo `.env` para configurações principais
- Linha de comando para overrides

### 2.6.2 Notificações
- Mensagens Telegram com formato padronizado
- Imagens anotadas com bounding boxes

### 2.6.3 Logs
- Logs em arquivo texto
- Níveis: DEBUG, INFO, WARNING, ERROR

## 2.7 Restrições

- Requer modelo YOLOv8 pré-treinado para fogo/fumaça
- Requer conexão com internet para Telegram
- Requer câmera acessível (USB, IP ou smartphone)
- Requer Docker instalado para execução containerizada

## 2.8 Glossário

- **YOLOv8**: You Only Look Once version 8 - modelo de detecção de objetos
- **RTSP**: Real Time Streaming Protocol - protocolo para streaming de vídeo
- **MJPEG**: Motion JPEG - formato de vídeo comprimido
- **Bounding Box**: Caixa delimitadora que marca região de detecção
- **Cooldown**: Período de espera entre ações
- **Persistence**: Persistência de detecção em múltiplos frames

