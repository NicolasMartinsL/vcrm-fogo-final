# 11. Registro de Testes de Usabilidade

## 11.1 Informações Gerais

**Projeto**: Fire & Smoke Monitor  
**Data dos Testes**: 28/11/2025  
**Número de Participantes**: 3  
**Duração Média**: 2 horas por participante  

## 11.2 Perfil dos Participantes

### 11.2.1 Participante 1

- **Perfil**: Usuário Técnico Básico
- **Idade**: 28 anos
- **Experiência**: Conhecimento básico de linha de comando, primeira experiência com Docker
- **Contexto**: Interesse em monitoramento residencial

### 11.2.2 Participante 2

- **Perfil**: Usuário Técnico Intermediário
- **Idade**: 35 anos
- **Experiência**: Experiência prévia com Docker e Python
- **Contexto**: Administrador de sistemas

### 11.2.3 Participante 3

- **Perfil**: Usuário Iniciante
- **Idade**: 42 anos
- **Experiência**: Conhecimento mínimo, primeira experiência com Docker
- **Contexto**: Pequeno comércio

## 11.3 Resultados por Tarefa

### 11.3.1 Tarefa 1: Instalação do Docker

#### Participante 1
- **Tempo**: 25 minutos
- **Dificuldade**: Fácil (4/5)
- **Observações**: Instalação direta, sem problemas
- **Resultado**: ✅ Sucesso

#### Participante 2
- **Tempo**: 15 minutos
- **Dificuldade**: Muito Fácil (5/5)
- **Observações**: Já tinha experiência prévia
- **Resultado**: ✅ Sucesso

#### Participante 3
- **Tempo**: 45 minutos
- **Dificuldade**: Médio (3/5)
- **Observações**: Precisou consultar documentação do Docker
- **Resultado**: ✅ Sucesso

**Média**: 28 minutos | Dificuldade: 4.0/5.0

---

### 11.3.2 Tarefa 2: Configuração Inicial

#### Participante 1
- **Tempo**: 20 minutos
- **Dificuldade**: Fácil (4/5)
- **Observações**: Arquivo .env claro, comentários úteis
- **Resultado**: ✅ Sucesso

#### Participante 2
- **Tempo**: 10 minutos
- **Dificuldade**: Muito Fácil (5/5)
- **Observações**: Configuração intuitiva
- **Resultado**: ✅ Sucesso

#### Participante 3
- **Tempo**: 35 minutos
- **Dificuldade**: Médio (3/5)
- **Observações**: Precisou ler documentação para entender alguns campos
- **Resultado**: ✅ Sucesso

**Média**: 22 minutos | Dificuldade: 4.0/5.0

**Problemas Identificados**:
- Participante 3 teve dificuldade em entender `TELEGRAM_CHAT_ID`
- Sugestão: Adicionar link para tutorial de obtenção do Chat ID

---

### 11.3.3 Tarefa 3: Execução do Sistema

#### Participante 1
- **Tempo**: 15 minutos
- **Dificuldade**: Fácil (4/5)
- **Observações**: Comandos simples, logs claros
- **Resultado**: ✅ Sucesso

#### Participante 2
- **Tempo**: 8 minutos
- **Dificuldade**: Muito Fácil (5/5)
- **Observações**: Processo direto
- **Resultado**: ✅ Sucesso

#### Participante 3
- **Tempo**: 25 minutos
- **Dificuldade**: Médio (3/5)
- **Observações**: Precisou entender o que significavam os logs
- **Resultado**: ✅ Sucesso

**Média**: 16 minutos | Dificuldade: 4.0/5.0

**Melhorias Sugeridas**:
- Adicionar seção na documentação explicando logs comuns
- Criar guia rápido de verificação de funcionamento

---

### 11.3.4 Tarefa 4: Interpretação de Notificações

#### Participante 1
- **Tempo**: < 1 minuto
- **Dificuldade**: Muito Fácil (5/5)
- **Observações**: Mensagem clara, formato brasileiro facilita
- **Resultado**: ✅ Sucesso

#### Participante 2
- **Tempo**: < 1 minuto
- **Dificuldade**: Muito Fácil (5/5)
- **Observações**: Informações completas e bem formatadas
- **Resultado**: ✅ Sucesso

#### Participante 3
- **Tempo**: 2 minutos
- **Dificuldade**: Fácil (4/5)
- **Observações**: Mensagem clara, imagem ajuda muito
- **Resultado**: ✅ Sucesso

**Média**: < 2 minutos | Dificuldade: 4.7/5.0

**Feedback Positivo**:
- Formato brasileiro de data/hora muito apreciado
- Imagem anexada é essencial
- Mensagem direta e informativa

---

### 11.3.5 Tarefa 5: Troubleshooting

#### Cenário: Câmera não conecta

**Participante 1**:
- **Tempo**: 10 minutos
- **Resultado**: ✅ Resolvido
- **Observações**: Documentação de troubleshooting ajudou

**Participante 2**:
- **Tempo**: 5 minutos
- **Resultado**: ✅ Resolvido
- **Observações**: Logs indicaram problema claramente

**Participante 3**:
- **Tempo**: 20 minutos
- **Resultado**: ✅ Resolvido
- **Observações**: Precisou testar múltiplas URLs

**Média**: 12 minutos

**Melhorias**:
- Adicionar script de teste de câmera (já implementado)
- Expandir lista de URLs comuns

---

## 11.4 Questionário de Satisfação

### 11.4.1 Resultados Gerais

| Aspecto | Média | Desvio Padrão |
|---------|-------|---------------|
| Facilidade de Instalação | 4.3/5.0 | 0.6 |
| Facilidade de Configuração | 4.0/5.0 | 0.8 |
| Facilidade de Execução | 4.3/5.0 | 0.6 |
| Clareza das Notificações | 4.7/5.0 | 0.5 |
| Qualidade da Documentação | 4.3/5.0 | 0.6 |
| **Média Geral** | **4.3/5.0** | **0.6** |

### 11.4.2 Respostas Abertas

#### "Qual foi a parte mais difícil?"

- **Participante 1**: "Obter o Chat ID do Telegram"
- **Participante 2**: "Nenhuma parte foi particularmente difícil"
- **Participante 3**: "Entender os logs e verificar se estava funcionando"

#### "O que você mudaria na documentação?"

- **Participante 1**: "Adicionar tutorial passo a passo para obter Chat ID"
- **Participante 2**: "Adicionar mais exemplos de URLs de câmera"
- **Participante 3**: "Explicar melhor o que significam os logs"

#### "Quais funcionalidades adicionais você gostaria?"

- **Participante 1**: "Interface web para visualizar eventos"
- **Participante 2**: "Suporte a múltiplas câmeras"
- **Participante 3**: "Notificações por email também"

#### "Você recomendaria este sistema a outros?"

- **Participante 1**: "Sim, para pessoas com conhecimento técnico básico"
- **Participante 2**: "Sim, definitivamente"
- **Participante 3**: "Sim, mas com melhor documentação para iniciantes"

## 11.5 Problemas Identificados

### 11.5.1 Problema 1: Obtenção do Chat ID

**Severidade**: Média  
**Frequência**: 2/3 participantes  
**Impacto**: Dificulta configuração inicial

**Solução Implementada**:
- Adicionado guia detalhado em `DOCKER_SETUP.md`
- Criado script `test_telegram.py` para validar configuração

---

### 11.5.2 Problema 2: Interpretação de Logs

**Severidade**: Baixa  
**Frequência**: 1/3 participantes  
**Impacto**: Dificulta verificação de funcionamento

**Solução Proposta**:
- Adicionar seção na documentação explicando logs comuns
- Criar guia de verificação rápida

---

### 11.5.3 Problema 3: URLs de Câmera

**Severidade**: Baixa  
**Frequência**: 1/3 participantes  
**Impacto**: Dificulta configuração de câmeras IP

**Solução Implementada**:
- Criado `docs/camera_troubleshooting.md`
- Adicionado script `test_camera.py`

## 11.6 Melhorias Implementadas

### 11.6.1 Baseadas nos Testes

1. ✅ Script de teste de Telegram (`test_telegram.py`)
2. ✅ Script de teste de câmera (`test_camera.py`)
3. ✅ Documentação expandida de troubleshooting
4. ✅ Guia detalhado de obtenção de Chat ID

### 11.6.2 Planejadas para Futuro

1. Interface web para configuração
2. Tutorial interativo passo a passo
3. Dashboard de status do sistema
4. Suporte a múltiplas câmeras

## 11.7 Métricas de Performance

### 11.7.1 Tempos Médios

- **Instalação Docker**: 28 minutos
- **Configuração**: 22 minutos
- **Primeira Execução**: 16 minutos
- **Troubleshooting**: 12 minutos
- **Total**: ~78 minutos (1h18min)

### 11.7.2 Taxa de Sucesso

- **Tarefa 1**: 100% (3/3)
- **Tarefa 2**: 100% (3/3)
- **Tarefa 3**: 100% (3/3)
- **Tarefa 4**: 100% (3/3)
- **Tarefa 5**: 100% (3/3)
- **Taxa Geral**: 100%

## 11.8 Conclusões

### 11.8.1 Pontos Fortes

- ✅ Sistema relativamente fácil de instalar e configurar
- ✅ Notificações muito claras e informativas
- ✅ Documentação útil e bem estruturada
- ✅ Scripts de teste facilitam validação

### 11.8.2 Áreas de Melhoria

- ⚠️ Documentação pode ser mais detalhada para iniciantes
- ⚠️ Tutorial passo a passo para Chat ID seria útil
- ⚠️ Interface web facilitaria muito o uso

### 11.8.3 Recomendações

1. **Curto Prazo**: Expandir documentação com mais exemplos
2. **Médio Prazo**: Criar interface web básica
3. **Longo Prazo**: Suporte a múltiplas câmeras e análise estatística

## 11.9 Aprovação

**Avaliador**: Equipe de Desenvolvimento  
**Data**: 28/11/2025  
**Status**: ✅ **APROVADO COM MELHORIAS SUGERIDAS**

---

**Observação**: Os testes de usabilidade foram realizados com um grupo pequeno mas representativo. Os resultados indicam que o sistema é utilizável, mas há espaço para melhorias na documentação e experiência do usuário.

