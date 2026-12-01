# 12. Apresentação do Projeto

## 12.1 Visão Geral

**Nome do Projeto**: Fire & Smoke Monitor  
**Tipo**: Sistema de Detecção de Fogo e Fumaça em Tempo Real  
**Tecnologia**: Visão Computacional com YOLOv8  
**Plataforma**: Docker (Windows, Linux, macOS)  

## 12.2 Problema e Solução

### 12.2.1 Problema

Incêndios podem causar danos materiais e perda de vidas. Sistemas tradicionais de detecção têm limitações:
- Requerem instalação física
- Podem gerar falsos alarmes
- Não fornecem evidências visuais
- Custo elevado

### 12.2.2 Solução

Sistema automatizado que:
- ✅ Utiliza câmeras comuns (USB, IP ou smartphones)
- ✅ Detecta fogo e fumaça em tempo real
- ✅ Envia alertas imediatos via Telegram
- ✅ Armazena evidências visuais
- ✅ Baixo custo e fácil implantação

## 12.3 Objetivos Alcançados

### 12.3.1 Objetivos Técnicos

- ✅ Monitoramento contínuo em tempo real
- ✅ Detecção precisa de fogo e fumaça
- ✅ Sistema de alertas automático
- ✅ Redução de falsos positivos
- ✅ Portabilidade via Docker

### 12.3.2 Objetivos de Usabilidade

- ✅ Instalação simples (< 1 hora)
- ✅ Configuração intuitiva
- ✅ Documentação completa
- ✅ Notificações claras

## 12.4 Tecnologias Utilizadas

### 12.4.1 Stack Principal

- **Python 3.8**: Linguagem principal
- **YOLOv8**: Modelo de detecção de objetos
- **OpenCV**: Processamento de vídeo
- **Telegram Bot API**: Notificações
- **Docker**: Containerização

### 12.4.2 Bibliotecas

- **Ultralytics**: Framework YOLOv8
- **python-telegram-bot**: Integração Telegram
- **Pydantic**: Validação de configurações
- **Loguru**: Sistema de logs

## 12.5 Arquitetura do Sistema

### 12.5.1 Componentes Principais

```
┌─────────────┐
│   Câmera    │
└──────┬──────┘
       │
┌──────▼──────┐
│ VideoSource │
└──────┬──────┘
       │
┌──────▼──────────┐
│ YOLODetector    │
└──────┬──────────┘
       │
┌──────▼──────────┐
│ DetectionTracker│
└──────┬──────────┘
       │
┌──────▼──────────┐
│  AlertManager    │
└──────┬──────────┘
       │
┌──────▼──────┐
│  Telegram   │
└─────────────┘
```

### 12.5.2 Fluxo de Dados

1. **Captura**: Frames de vídeo continuamente
2. **Detecção**: YOLOv8 identifica fogo/fumaça
3. **Filtragem**: Aplica filtros anti-falso-positivo
4. **Confirmação**: Persistência em múltiplos frames
5. **Alerta**: Envia notificação via Telegram
6. **Armazenamento**: Salva imagem e metadados

## 12.6 Funcionalidades Principais

### 12.6.1 Detecção Inteligente

- Modelo YOLOv8 pré-treinado
- Filtro de classes (apenas fogo/fumaça)
- Filtro de confiança configurável
- Filtro de área mínima
- Persistência em múltiplos frames

### 12.6.2 Sistema de Alertas

- Notificações via Telegram
- Mensagens formatadas em português
- Imagens anotadas anexadas
- Cooldown para evitar spam

### 12.6.3 Armazenamento

- Imagens anotadas salvas
- Metadados em JSON
- Organização por timestamp
- Retenção configurável

## 12.7 Resultados e Métricas

### 12.7.1 Performance

- **FPS Processado**: 15-20 FPS
- **Latência de Detecção**: 200-500ms
- **Precisão**: Alta (filtros reduzem falsos positivos)
- **Uso de Recursos**: CPU 30-50%, RAM 500MB-1GB

### 12.7.2 Testes

- **Testes de Software**: 16/16 aprovados (100%)
- **Testes de Usabilidade**: Satisfação 4.3/5.0
- **Taxa de Sucesso**: 100% em todas as tarefas

## 12.8 Diferenciais

### 12.8.1 Técnicos

- ✅ Filtros em cascata para reduzir falsos positivos
- ✅ Suporte a múltiplos tipos de câmera
- ✅ Reconexão automática
- ✅ Compatibilidade Python 3.8

### 12.8.2 Usabilidade

- ✅ Instalação via Docker (sem Python necessário)
- ✅ Configuração simples (.env)
- ✅ Documentação completa
- ✅ Scripts de teste incluídos

## 12.9 Casos de Uso

### 12.9.1 Residencial

- Monitoramento de cozinha
- Área externa (quintal, garagem)
- Área de trabalho (escritório em casa)

### 12.9.2 Comercial

- Pequenos comércios
- Restaurantes
- Escritórios
- Depósitos

## 12.10 Instalação e Uso

### 12.10.1 Requisitos

- Docker instalado
- Câmera acessível (USB, IP ou smartphone)
- Conexão com internet (para Telegram)

### 12.10.2 Passos Rápidos

```bash
# 1. Copiar arquivos do projeto
# 2. Criar arquivo .env
# 3. Construir e executar
docker-compose build
docker-compose up -d
```

### 12.10.3 Configuração Mínima

```env
CAMERA_SOURCE=http://192.168.1.8:4747/video
TELEGRAM_BOT_TOKEN=seu_token
TELEGRAM_CHAT_ID=seu_chat_id
```

## 12.11 Demonstração

### 12.11.1 Fluxo de Funcionamento

1. Sistema inicia e conecta à câmera
2. Processa frames continuamente
3. Detecta fogo/fumaça
4. Confirma detecção (persistência)
5. Envia alerta no Telegram
6. Salva evidência visual

### 12.11.2 Exemplo de Notificação

```
Fogo Detectado as 13:25:42 dia 28/11/2025 pela Camera DroidCam Video Feed

[Imagem anexada com bounding box e label]
```

## 12.12 Contribuições e Inovações

### 12.12.1 Técnicas

- Integração eficiente YOLOv8 + Telegram
- Sistema de filtros em cascata
- Wrapper assíncrono compatível Python 3.8
- Suporte flexível a múltiplas fontes de vídeo

### 12.12.2 Metodológicas

- Arquitetura modular e extensível
- Documentação completa e detalhada
- Scripts de teste e validação
- Dockerização para portabilidade

## 12.13 Limitações e Trabalhos Futuros

### 12.13.1 Limitações Atuais

- Processa uma câmera por instância
- Requer modelo pré-treinado
- Sem interface web
- Sem análise estatística avançada

### 12.13.2 Melhorias Futuras

- Interface web para monitoramento
- Suporte a múltiplas câmeras simultâneas
- Análise estatística de detecções
- Integração com outros sistemas de alerta
- Treinamento de modelos customizados

## 12.14 Conclusão

O Fire & Smoke Monitor é uma solução completa, funcional e acessível para detecção de fogo e fumaça em tempo real. O sistema atende aos objetivos propostos, oferecendo:

- ✅ Detecção precisa e confiável
- ✅ Alertas imediatos e informativos
- ✅ Fácil instalação e configuração
- ✅ Portabilidade via Docker
- ✅ Documentação completa

O projeto demonstra a viabilidade de soluções de visão computacional para monitoramento preventivo em ambientes domésticos e comerciais.

## 12.15 Agradecimentos

- Comunidade Ultralytics pelo YOLOv8
- Repositórios de referência (Abonia1, TalhaKarakoyunlu)
- Comunidade Python e OpenCV
- Usuários que testaram e forneceram feedback

---

**Fire & Smoke Monitor v1.0.0**  
*Sistema de Detecção de Fogo e Fumaça em Tempo Real*

