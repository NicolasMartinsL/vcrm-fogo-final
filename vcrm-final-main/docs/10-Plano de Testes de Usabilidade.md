# 10. Plano de Testes de Usabilidade

## 10.1 Objetivo

Este documento descreve o plano de testes de usabilidade para o Fire & Smoke Monitor, focando na facilidade de instalação, configuração e uso do sistema.

## 10.2 Escopo

### 10.2.1 Aspectos a Avaliar

- Facilidade de instalação
- Clareza da documentação
- Simplicidade de configuração
- Compreensão das notificações
- Facilidade de troubleshooting

### 10.2.2 Público-Alvo dos Testes

- Usuários técnicos com conhecimento básico
- Usuários sem experiência prévia com Python/Docker
- Administradores de sistemas

## 10.3 Perfil dos Usuários

### 10.3.1 Perfil 1: Usuário Técnico Básico

- Conhecimento básico de linha de comando
- Familiaridade com edição de arquivos de texto
- Experiência prévia com Docker (opcional)

### 10.3.2 Perfil 2: Usuário Iniciante

- Conhecimento mínimo de computação
- Sem experiência com Python
- Primeira experiência com Docker

## 10.4 Tarefas de Teste

### 10.4.1 Tarefa 1: Instalação do Docker

**Objetivo**: Avaliar facilidade de instalação do Docker

**Passos**:
1. Baixar Docker Desktop
2. Instalar Docker
3. Verificar instalação

**Critérios de Sucesso**:
- Instalação completa em menos de 30 minutos
- Docker funcionando corretamente
- Sem erros críticos

**Métricas**:
- Tempo de instalação
- Número de tentativas
- Erros encontrados

---

### 10.4.2 Tarefa 2: Configuração Inicial

**Objetivo**: Avaliar facilidade de configuração do sistema

**Passos**:
1. Copiar arquivos do projeto
2. Criar arquivo `.env` baseado em `env.example`
3. Configurar câmera
4. Configurar Telegram

**Critérios de Sucesso**:
- Configuração completa em menos de 15 minutos
- Sem necessidade de consultar documentação extensiva
- Validação de configuração bem-sucedida

**Métricas**:
- Tempo de configuração
- Número de consultas à documentação
- Erros de configuração

---

### 10.4.3 Tarefa 3: Execução do Sistema

**Objetivo**: Avaliar facilidade de execução

**Passos**:
1. Executar `docker-compose build`
2. Executar `docker-compose up -d`
3. Verificar logs
4. Confirmar funcionamento

**Critérios de Sucesso**:
- Execução bem-sucedida seguindo documentação
- Sistema inicia sem erros
- Logs claros e informativos

**Métricas**:
- Tempo até primeira execução
- Compreensão dos logs
- Facilidade de verificação

---

### 10.4.4 Tarefa 4: Interpretação de Notificações

**Objetivo**: Avaliar clareza das notificações Telegram

**Passos**:
1. Receber notificação de teste
2. Interpretar informações da mensagem
3. Verificar imagem anexada

**Critérios de Sucesso**:
- Mensagem clara e compreensível
- Informações essenciais presentes
- Formato consistente

**Métricas**:
- Tempo para compreender mensagem
- Clareza das informações
- Satisfação com formato

---

### 10.4.5 Tarefa 5: Troubleshooting

**Objetivo**: Avaliar facilidade de resolver problemas comuns

**Cenários**:
1. Câmera não conecta
2. Telegram não envia mensagens
3. Sistema não detecta fogo/fumaça

**Critérios de Sucesso**:
- Documentação ajuda a resolver problemas
- Mensagens de erro são claras
- Solução encontrada em tempo razoável

**Métricas**:
- Tempo para identificar problema
- Facilidade de encontrar solução
- Eficácia da documentação

## 10.5 Métricas de Usabilidade

### 10.5.1 Eficiência

- Tempo para completar tarefas
- Número de erros cometidos
- Necessidade de ajuda externa

### 10.5.2 Eficácia

- Taxa de conclusão de tarefas
- Precisão na execução
- Satisfação do usuário

### 10.5.3 Satisfação

- Facilidade percebida
- Clareza da documentação
- Recomendação a outros usuários

## 10.6 Questionário de Avaliação

### 10.6.1 Escala de Facilidade (1-5)

1. Quão fácil foi instalar o Docker?
2. Quão fácil foi configurar o sistema?
3. Quão fácil foi executar o sistema?
4. Quão claras são as notificações?
5. Quão útil é a documentação?

### 10.6.2 Questões Abertas

1. Qual foi a parte mais difícil?
2. O que você mudaria na documentação?
3. Quais funcionalidades adicionais você gostaria?
4. Você recomendaria este sistema a outros?

## 10.7 Cenários de Teste

### 10.7.1 Cenário 1: Primeira Instalação

**Contexto**: Usuário nunca usou o sistema antes

**Tarefas**:
1. Instalar Docker
2. Configurar sistema
3. Executar pela primeira vez
4. Receber primeira notificação

**Avaliação**: Tempo total e facilidade percebida

---

### 10.7.2 Cenário 2: Configuração de Nova Câmera

**Contexto**: Usuário já tem sistema funcionando, quer trocar câmera

**Tarefas**:
1. Identificar onde configurar nova câmera
2. Atualizar configuração
3. Reiniciar sistema
4. Verificar funcionamento

**Avaliação**: Facilidade de modificação

---

### 10.7.3 Cenário 3: Resolução de Problema

**Contexto**: Sistema parou de funcionar

**Tarefas**:
1. Identificar problema
2. Consultar documentação
3. Aplicar solução
4. Verificar correção

**Avaliação**: Eficácia da documentação de troubleshooting

## 10.8 Critérios de Aceitação

### 10.8.1 Instalação

- ✅ Instalação completa em menos de 1 hora
- ✅ Sem necessidade de conhecimento avançado
- ✅ Documentação clara e suficiente

### 10.8.2 Configuração

- ✅ Configuração básica em menos de 30 minutos
- ✅ Arquivo .env auto-explicativo
- ✅ Validação de erros clara

### 10.8.3 Uso

- ✅ Execução simples (1-2 comandos)
- ✅ Logs informativos
- ✅ Notificações claras

### 10.8.4 Documentação

- ✅ Guias passo a passo disponíveis
- ✅ Exemplos práticos
- ✅ Troubleshooting completo

## 10.9 Cronograma

- **Semana 1**: Recrutamento de usuários
- **Semana 2**: Execução de testes
- **Semana 3**: Análise de resultados
- **Semana 4**: Implementação de melhorias

## 10.10 Resultados Esperados

### 10.10.1 Métricas Alvo

- **Tempo de instalação**: < 1 hora
- **Tempo de configuração**: < 30 minutos
- **Taxa de sucesso**: > 90%
- **Satisfação**: > 4.0/5.0

### 10.10.2 Melhorias Identificadas

- Pontos de confusão na documentação
- Comandos que podem ser simplificados
- Informações faltantes
- Funcionalidades desejadas

## 10.11 Limitações

### 10.11.1 Restrições

- Testes realizados com usuários técnicos
- Ambiente controlado
- Número limitado de participantes

### 10.11.2 Considerações

- Resultados podem variar com diferentes níveis de conhecimento
- Necessário validar com usuários reais em produção
- Melhorias contínuas baseadas em feedback

