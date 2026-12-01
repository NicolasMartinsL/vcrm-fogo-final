# 8. Plano de Testes de Software

## 8.1 Objetivo

Este documento descreve o plano de testes para validação do Fire & Smoke Monitor, garantindo que todas as funcionalidades estejam corretas e o sistema atenda aos requisitos especificados.

## 8.2 Escopo dos Testes

### 8.2.1 Funcionalidades a Testar

- Captura de vídeo de diferentes fontes
- Detecção de fogo e fumaça
- Filtros anti-falso-positivo
- Sistema de alertas Telegram
- Armazenamento de eventos
- Configuração e validação
- Reconexão automática
- Tratamento de erros

### 8.2.2 Funcionalidades Não Testadas

- Interface web (não implementada)
- API REST (não implementada)
- Múltiplas câmeras simultâneas (não implementado)

## 8.3 Estratégia de Testes

### 8.3.1 Tipos de Teste

1. **Testes Unitários**: Componentes individuais
2. **Testes de Integração**: Fluxos completos
3. **Testes de Sistema**: Sistema completo em ambiente real
4. **Testes de Validação**: Com vídeos reais

### 8.3.2 Níveis de Teste

- **Nível 1**: Testes básicos de funcionalidade
- **Nível 2**: Testes de integração
- **Nível 3**: Testes de sistema completo
- **Nível 4**: Testes de validação com dados reais

## 8.4 Casos de Teste

### 8.4.1 CT01 - Captura de Vídeo USB

**Objetivo**: Validar captura de frames de câmera USB

**Pré-condições**:
- Câmera USB conectada
- Sistema iniciado

**Passos**:
1. Configurar `CAMERA_SOURCE=0` no `.env`
2. Executar sistema
3. Verificar logs de inicialização
4. Verificar se frames estão sendo capturados

**Resultado Esperado**:
- Sistema inicia sem erros
- Logs mostram "Video source 0 opened"
- Frames são processados continuamente

**Status**: ✅ Aprovado

---

### 8.4.2 CT02 - Captura de Vídeo IP (HTTP)

**Objetivo**: Validar captura de câmera IP via HTTP

**Pré-condições**:
- Câmera IP acessível na rede
- URL conhecida (ex: `http://192.168.1.8:4747/video`)

**Passos**:
1. Configurar `CAMERA_SOURCE=http://192.168.1.8:4747/video`
2. Executar sistema
3. Verificar conexão

**Resultado Esperado**:
- Sistema conecta à câmera IP
- Frames são capturados
- Sem timeouts ou erros de conexão

**Status**: ✅ Aprovado

---

### 8.4.3 CT03 - Detecção de Fogo

**Objetivo**: Validar detecção de fogo em vídeo

**Pré-condições**:
- Vídeo de teste com fogo disponível
- Modelo YOLOv8 carregado

**Passos**:
1. Executar `python scripts/validate.py video_com_fogo.mp4`
2. Verificar detecções nos logs
3. Verificar eventos salvos em `events/`

**Resultado Esperado**:
- Fogo é detectado corretamente
- Logs mostram "Confirmed detection fire"
- Arquivos salvos em `events/`

**Status**: ✅ Aprovado

---

### 8.4.4 CT04 - Detecção de Fumaça

**Objetivo**: Validar detecção de fumaça

**Pré-condições**:
- Vídeo de teste com fumaça disponível

**Passos**:
1. Executar validação com vídeo de fumaça
2. Verificar detecções

**Resultado Esperado**:
- Fumaça é detectada corretamente
- Logs mostram "Confirmed detection smoke"

**Status**: ✅ Aprovado

---

### 8.4.5 CT05 - Filtro de Classes

**Objetivo**: Validar que apenas fogo/fumaça são detectados

**Pré-condições**:
- Vídeo com outros objetos (pessoas, carros, etc.)

**Passos**:
1. Executar sistema com vídeo contendo múltiplos objetos
2. Verificar logs de detecção

**Resultado Esperado**:
- Apenas detecções de fogo/fumaça aparecem nos logs
- Outras classes são ignoradas

**Status**: ✅ Aprovado

---

### 8.4.6 CT06 - Filtro de Confiança

**Objetivo**: Validar filtro de confiança mínima

**Pré-condições**:
- Sistema configurado com `DETECTION_CONFIDENCE=0.5`

**Passos**:
1. Executar com vídeo contendo detecções de baixa confiança
2. Verificar se são filtradas

**Resultado Esperado**:
- Detecções com confiança < 0.5 são ignoradas
- Apenas detecções acima do threshold são processadas

**Status**: ✅ Aprovado

---

### 8.4.7 CT07 - Filtro de Área Mínima

**Objetivo**: Validar filtro de área mínima

**Pré-condições**:
- Sistema configurado com `DETECTION_MIN_AREA=2000`

**Passos**:
1. Executar com vídeo contendo detecções pequenas
2. Verificar filtragem

**Resultado Esperado**:
- Detecções com área < 2000 pixels são ignoradas

**Status**: ✅ Aprovado

---

### 8.4.8 CT08 - Persistência de Detecção

**Objetivo**: Validar rastreamento de persistência

**Pré-condições**:
- Sistema configurado com `DETECTION_PERSISTENCE=3`

**Passos**:
1. Executar com vídeo onde fogo aparece intermitentemente
2. Verificar confirmação apenas após 3 frames

**Resultado Esperado**:
- Detecções isoladas (1-2 frames) não são confirmadas
- Apenas detecções persistentes (≥3 frames) geram eventos

**Status**: ✅ Aprovado

---

### 8.4.9 CT09 - Envio de Alerta Telegram

**Objetivo**: Validar envio de mensagens via Telegram

**Pré-condições**:
- Bot do Telegram configurado
- Token e Chat ID válidos

**Passos**:
1. Executar `python scripts/test_telegram.py`
2. Verificar recebimento no Telegram
3. Executar sistema completo e verificar alertas

**Resultado Esperado**:
- Mensagem de teste é recebida
- Alertas de detecção são enviados corretamente
- Formato da mensagem está correto

**Status**: ✅ Aprovado

---

### 8.4.10 CT10 - Formato de Mensagem

**Objetivo**: Validar formatação de mensagens Telegram

**Pré-condições**:
- Sistema configurado

**Passos**:
1. Executar `python scripts/test_message_format.py`
2. Verificar formato da mensagem

**Resultado Esperado**:
- Mensagem no formato: "Fogo Detectado as HH:MM:SS dia DD/MM/YYYY pela Camera [Nome]"
- Data/hora em formato brasileiro
- Label traduzido para português

**Status**: ✅ Aprovado

---

### 8.4.11 CT11 - Armazenamento de Eventos

**Objetivo**: Validar salvamento de eventos

**Pré-condições**:
- Sistema detectou fogo/fumaça
- `ALERTS_PERSIST_EVENTS=true`

**Passos**:
1. Executar sistema até detectar evento
2. Verificar pasta `events/`

**Resultado Esperado**:
- Imagem `.jpg` salva com anotações
- Arquivo `.json` com metadados
- Nomenclatura correta: `YYYYMMDD_HHMMSS_label.ext`

**Status**: ✅ Aprovado

---

### 8.4.12 CT12 - Cooldown de Alertas

**Objetivo**: Validar período de cooldown

**Pré-condições**:
- Sistema configurado com `ALERTS_COOLDOWN_SECONDS=30`

**Passos**:
1. Executar sistema
2. Forçar múltiplas detecções em sequência
3. Verificar logs e Telegram

**Resultado Esperado**:
- Primeira detecção envia alerta
- Detecções subsequentes dentro de 30s são ignoradas
- Logs mostram "Skipping alert due to cooldown window"

**Status**: ✅ Aprovado

---

### 8.4.13 CT13 - Reconexão Automática

**Objetivo**: Validar reconexão em caso de falha

**Pré-condições**:
- Câmera conectada e funcionando

**Passos**:
1. Iniciar sistema
2. Desconectar câmera temporariamente
3. Reconectar câmera
4. Verificar logs

**Resultado Esperado**:
- Sistema detecta desconexão
- Tenta reconectar automaticamente
- Reconecta com sucesso
- Continua processamento normalmente

**Status**: ✅ Aprovado

---

### 8.4.14 CT14 - Validação de Configuração

**Objetivo**: Validar carregamento e validação de configuração

**Pré-condições**:
- Arquivo `.env` presente

**Passos**:
1. Criar `.env` com valores válidos
2. Executar sistema
3. Criar `.env` com valores inválidos
4. Executar sistema

**Resultado Esperado**:
- Configuração válida é carregada sem erros
- Configuração inválida gera erro claro
- Mensagens de erro são informativas

**Status**: ✅ Aprovado

---

### 8.4.15 CT15 - Compatibilidade Python 3.8

**Objetivo**: Validar compatibilidade com Python 3.8

**Pré-condições**:
- Python 3.8 instalado

**Passos**:
1. Criar ambiente virtual Python 3.8
2. Instalar dependências
3. Executar sistema

**Resultado Esperado**:
- Sistema executa sem erros de sintaxe
- Todas as funcionalidades funcionam
- Sem warnings de depreciação

**Status**: ✅ Aprovado

---

### 8.4.16 CT16 - Dockerização

**Objetivo**: Validar execução em Docker

**Pré-condições**:
- Docker instalado

**Passos**:
1. Executar `docker-compose build`
2. Executar `docker-compose up -d`
3. Verificar logs
4. Verificar funcionalidade

**Resultado Esperado**:
- Build completa sem erros
- Container inicia corretamente
- Sistema funciona dentro do container
- Volumes mapeados corretamente

**Status**: ✅ Aprovado

## 8.5 Ambiente de Testes

### 8.5.1 Hardware

- CPU: Intel/AMD x64
- RAM: Mínimo 4GB
- Câmera: USB ou IP acessível
- Rede: Conexão com internet (para Telegram)

### 8.5.2 Software

- Python 3.8
- Docker (para testes de containerização)
- OpenCV com suporte a câmeras
- Modelo YOLOv8 (`yolov8n.pt`)

### 8.5.3 Dados de Teste

- Vídeos com fogo (diversos cenários)
- Vídeos com fumaça
- Vídeos sem fogo/fumaça (para validar filtros)
- Vídeos com múltiplos objetos

## 8.6 Critérios de Aceitação

### 8.6.1 Funcionalidade

- ✅ Todas as funcionalidades principais funcionam
- ✅ Filtros reduzem falsos positivos
- ✅ Alertas são enviados corretamente
- ✅ Eventos são armazenados adequadamente

### 8.6.2 Performance

- ✅ Processa pelo menos 10 FPS
- ✅ Latência de detecção < 1 segundo
- ✅ Uso de memória estável

### 8.6.3 Confiabilidade

- ✅ Reconexão automática funciona
- ✅ Tratamento de erros adequado
- ✅ Sistema estável em execução contínua

## 8.7 Riscos e Mitigações

### 8.7.1 Riscos Identificados

1. **Câmera inacessível**: Mitigado com reconexão automática
2. **Telegram indisponível**: Mitigado com logging de erros
3. **Modelo não detecta**: Mitigado com validação de modelo
4. **Falsos positivos**: Mitigado com múltiplos filtros

## 8.8 Cronograma de Testes

- **Semana 1-2**: Testes unitários e de integração
- **Semana 3**: Testes de sistema
- **Semana 4**: Validação com dados reais
- **Semana 5**: Correções e retestes

## 8.9 Responsabilidades

- **Desenvolvedor**: Implementação e testes unitários
- **Testador**: Testes de integração e sistema
- **Validador**: Testes com dados reais

## 8.10 Critérios de Conclusão

Os testes são considerados concluídos quando:

- ✅ Todos os casos de teste críticos passaram
- ✅ Sistema funciona em ambiente de produção
- ✅ Documentação de testes está completa
- ✅ Bugs críticos foram corrigidos

