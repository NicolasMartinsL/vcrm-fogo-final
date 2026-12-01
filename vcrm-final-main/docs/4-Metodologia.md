# 4. Metodologia

## 4.1 Metodologia de Desenvolvimento

O projeto foi desenvolvido utilizando uma abordagem **ágil e iterativa**, focada em entregas incrementais e validação contínua. A metodologia combina elementos de:

- **Desenvolvimento Incremental**: Funcionalidades implementadas e testadas progressivamente
- **Prototipagem Rápida**: Validação de conceitos antes da implementação completa
- **Test-Driven Development (TDD)**: Testes criados para validar funcionalidades críticas

## 4.2 Fases do Projeto

### 4.2.1 Fase 1: Planejamento e Análise (Semana 1)

**Atividades**:
- Levantamento de requisitos
- Pesquisa de tecnologias adequadas
- Análise de repositórios similares (YOLOv8 Fire & Smoke Detection)
- Definição da arquitetura inicial
- Escolha das ferramentas e bibliotecas

**Entregas**:
- Documentação de requisitos
- Especificação técnica inicial
- Lista de dependências

### 4.2.2 Fase 2: Estruturação e Configuração (Semana 2)

**Atividades**:
- Criação da estrutura de diretórios
- Configuração do ambiente de desenvolvimento
- Implementação do sistema de configuração (Pydantic)
- Sistema de logging (Loguru)
- Estrutura modular do código

**Entregas**:
- Estrutura base do projeto
- Sistema de configuração funcional
- Módulos de base (config, logging, types)

### 4.2.3 Fase 3: Implementação Core (Semana 3-4)

**Atividades**:
- Implementação do módulo de captura de vídeo
- Integração com YOLOv8
- Sistema de detecção e filtros
- Pipeline de processamento
- Sistema de rastreamento de detecções

**Entregas**:
- Módulo de vídeo (video_source.py)
- Módulo de detecção (detector.py)
- Pipeline de processamento (pipeline.py)

### 4.2.4 Fase 4: Sistema de Alertas (Semana 5)

**Atividades**:
- Integração com Telegram Bot API
- Sistema de armazenamento de eventos
- Formatação de mensagens
- Tratamento de erros e reconexão

**Entregas**:
- Módulo de alertas (alerts.py)
- Sistema de persistência de eventos
- Integração completa com Telegram

### 4.2.5 Fase 5: Dockerização e Deploy (Semana 6)

**Atividades**:
- Criação do Dockerfile
- Configuração do docker-compose.yml
- Otimização para produção
- Documentação de instalação
- Testes de portabilidade

**Entregas**:
- Dockerfile otimizado
- docker-compose.yml configurado
- Documentação de instalação (DOCKER_SETUP.md)

### 4.2.6 Fase 6: Testes e Validação (Semana 7)

**Atividades**:
- Testes unitários de componentes
- Testes de integração
- Validação com vídeos de teste
- Testes de usabilidade
- Correção de bugs identificados

**Entregas**:
- Scripts de validação
- Relatório de testes
- Correções implementadas

### 4.2.7 Fase 7: Documentação e Finalização (Semana 8)

**Atividades**:
- Documentação técnica completa
- Guias de uso
- Documentação de API
- Preparação de apresentação

**Entregas**:
- Documentação completa
- Guias de instalação e uso
- Apresentação do projeto

## 4.3 Ferramentas e Tecnologias

### 4.3.1 Desenvolvimento

- **Linguagem**: Python 3.8
- **IDE**: Visual Studio Code / PyCharm
- **Controle de Versão**: Git
- **Gerenciamento de Dependências**: pip + requirements.txt

### 4.3.2 Bibliotecas Principais

- **YOLOv8 (Ultralytics)**: Detecção de objetos
- **OpenCV**: Processamento de vídeo
- **python-telegram-bot**: Integração Telegram
- **Pydantic**: Validação de configurações
- **Loguru**: Sistema de logs

### 4.3.3 Containerização

- **Docker**: Containerização da aplicação
- **Docker Compose**: Orquestração de serviços

### 4.3.4 Testes

- **Scripts de Validação**: Testes manuais com vídeos
- **Testes de Integração**: Validação de fluxos completos

## 4.4 Estrutura de Código

### 4.4.1 Arquitetura Modular

O código foi organizado em módulos com responsabilidades bem definidas:

```
src/app/
├── __init__.py          # Inicialização do pacote
├── main.py             # Ponto de entrada principal
├── config.py           # Configuração e validação
├── video_source.py     # Captura de vídeo
├── detector.py         # Detecção YOLOv8
├── pipeline.py         # Pipeline de processamento
├── alerts.py           # Sistema de alertas
├── types.py            # Tipos de dados
├── cli.py              # Interface de linha de comando
├── logging_utils.py    # Configuração de logs
└── annotator.py        # Anotação de imagens
```

### 4.4.2 Princípios de Design

- **Separação de Responsabilidades**: Cada módulo tem uma função específica
- **Baixo Acoplamento**: Módulos independentes quando possível
- **Alta Coesão**: Funcionalidades relacionadas agrupadas
- **DRY (Don't Repeat Yourself)**: Reutilização de código
- **KISS (Keep It Simple, Stupid)**: Simplicidade sobre complexidade

## 4.5 Processo de Testes

### 4.5.1 Testes Unitários

- Testes de funções individuais
- Validação de lógica de negócio
- Testes de formatação e conversão

### 4.5.2 Testes de Integração

- Fluxo completo de captura → detecção → alerta
- Integração com Telegram
- Persistência de eventos

### 4.5.3 Testes de Validação

- Testes com vídeos reais de fogo/fumaça
- Testes com diferentes tipos de câmera
- Validação de performance

## 4.6 Gestão de Configuração

### 4.6.1 Versionamento

- Git para controle de versão
- Commits descritivos
- Branches para features

### 4.6.2 Gerenciamento de Dependências

- `requirements.txt` com versões específicas
- Compatibilidade Python 3.8
- Dependências testadas e validadas

## 4.7 Documentação

### 4.7.1 Documentação de Código

- Docstrings em todas as funções e classes
- Comentários explicativos em código complexo
- Type hints para melhor legibilidade

### 4.7.2 Documentação de Usuário

- README.md com instruções básicas
- DOCKER_SETUP.md com guia completo
- Comentários no arquivo .env de exemplo

## 4.8 Metodologia de Resolução de Problemas

### 4.8.1 Identificação

- Análise de logs
- Reprodução de erros
- Isolamento de componentes

### 4.8.2 Resolução

- Correção incremental
- Testes após cada correção
- Validação de solução

### 4.8.3 Validação

- Testes de regressão
- Validação em ambiente similar à produção
- Documentação de soluções

## 4.9 Lições Aprendidas

### 4.9.1 Desafios Enfrentados

1. **Compatibilidade Python 3.8**: Ajustes de sintaxe moderna
2. **API Assíncrona Telegram**: Implementação de wrapper síncrono
3. **Conexão com Câmeras IP**: Configuração de timeouts e backends
4. **Filtros de Detecção**: Ajuste fino de parâmetros

### 4.9.2 Soluções Implementadas

1. Uso de `typing` module para compatibilidade
2. Wrapper assíncrono com `asyncio`
3. Múltiplos backends OpenCV e reconexão automática
4. Filtros em cascata (confiança → área → persistência)

## 4.10 Próximos Passos

- Implementação de testes automatizados (pytest)
- Interface web para monitoramento
- Suporte a múltiplas câmeras simultâneas
- Análise estatística de detecções
- Integração com outros sistemas de alerta

