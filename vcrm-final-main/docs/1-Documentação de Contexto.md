# 1. Documentação de Contexto

## 1.1 Introdução

O **Fire & Smoke Monitor** é um sistema de monitoramento preventivo desenvolvido para detectar sinais de fogo e fumaça em tempo real utilizando técnicas de visão computacional. O projeto foi desenvolvido com foco em ambientes domésticos e pequenos comércios, oferecendo uma solução acessível e prática de monitoramento preventivo.

## 1.2 Contexto do Problema

Incêndios são eventos que podem causar danos materiais significativos e, em casos extremos, perda de vidas. A detecção precoce é fundamental para minimizar esses riscos. Sistemas tradicionais de detecção de incêndio, como sensores de fumaça, têm limitações:

- Requerem instalação física em pontos específicos
- Podem gerar falsos alarmes
- Não fornecem evidências visuais imediatas
- Têm custo elevado para cobertura completa

A visão computacional oferece uma alternativa moderna que aproveita câmeras já existentes (USB, IP ou smartphones) para monitoramento contínuo e detecção automática.

## 1.3 Justificativa

O desenvolvimento deste sistema justifica-se pelos seguintes fatores:

1. **Acessibilidade**: Utiliza câmeras comuns (USB, IP ou smartphones) já disponíveis
2. **Custo-benefício**: Solução de baixo custo comparada a sistemas profissionais
3. **Flexibilidade**: Funciona com diferentes tipos de câmera e pode ser implantado via Docker
4. **Tempo Real**: Detecção imediata com notificações automáticas via Telegram
5. **Evidências Visuais**: Captura e armazena imagens das detecções para análise posterior

## 1.4 Objetivos

### 1.4.1 Objetivo Geral

Desenvolver um sistema automatizado de detecção de fogo e fumaça em tempo real utilizando visão computacional, capaz de monitorar ambientes continuamente e notificar usuários imediatamente em caso de detecção confirmada.

### 1.4.2 Objetivos Específicos

- Monitorar ambientes em tempo real através de câmeras (USB, IP ou smartphone)
- Detectar sinais de fogo e fumaça utilizando modelo YOLOv8
- Emitir alertas imediatos via Telegram com imagens capturadas
- Reduzir falsos positivos através de filtros temporais e espaciais
- Fornecer solução acessível e fácil de implantar (Docker)
- Garantir portabilidade e flexibilidade de execução

## 1.5 Escopo do Projeto

### 1.5.1 Incluído no Escopo

- Detecção de fogo e fumaça em vídeo em tempo real
- Suporte a múltiplos tipos de câmera (USB, IP, RTSP, HTTP)
- Sistema de alertas via Telegram
- Armazenamento local de eventos detectados
- Filtros anti-falso-positivo (confiança, área mínima, persistência)
- Empacotamento Docker para fácil implantação
- Sistema de logs e monitoramento

### 1.5.2 Fora do Escopo

- Detecção de outros tipos de emergência (invasão, vazamento, etc.)
- Interface gráfica web ou desktop
- Integração com sistemas de alarme físicos
- Treinamento de modelos customizados (utiliza modelo pré-treinado)
- Análise histórica ou relatórios estatísticos avançados

## 1.6 Público-Alvo

O sistema é direcionado a:

- **Residências**: Monitoramento de áreas internas e externas
- **Pequenos Comércios**: Lojas, escritórios, restaurantes
- **Usuários Técnicos**: Pessoas com conhecimento básico de configuração de software
- **Ambientes que necessitam monitoramento preventivo**: Cozinhas, áreas de trabalho, depósitos

## 1.7 Tecnologias Utilizadas

- **Python 3.8**: Linguagem de programação principal
- **YOLOv8 (Ultralytics)**: Modelo de detecção de objetos
- **OpenCV**: Processamento de vídeo e imagens
- **Telegram Bot API**: Sistema de notificações
- **Docker**: Containerização e empacotamento
- **Pydantic**: Validação de configurações
- **Loguru**: Sistema de logging

## 1.8 Estrutura do Documento

Esta documentação está organizada em 13 seções que cobrem desde o contexto do projeto até referências bibliográficas, incluindo especificações técnicas, arquitetura, implementação, testes e apresentação final.

