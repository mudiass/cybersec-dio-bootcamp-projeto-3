# 🛡️ DIO Security Agent — Agente Especializado em Análise de Vulnerabilidades

## 📌 Sobre o Projeto

O **DIO Security Agent** é uma especialização do projeto original [DIO Agent](https://github.com/digitalinnovationone/dio-agent), desenvolvida com o objetivo de transformar um agente de inteligência artificial em um mentor especializado em **Cibersegurança e Análise de Vulnerabilidades (Application Security)**.

A proposta consiste em utilizar Skills, arquivos de conhecimento e definições de comportamento para orientar o agente na identificação, avaliação e mitigação de vulnerabilidades em aplicações e infraestruturas.

Diferentemente de um assistente convencional, o agente é orientado a compreender o contexto antes de apresentar recomendações, considerando fatores como impacto, probabilidade e severidade dos riscos identificados.

O projeto demonstra como é possível especializar um agente de IA por meio de instruções estruturadas e engenharia de contexto, sem a necessidade de treinar um novo modelo.

Desenvolvido como parte dos desafios práticos da formação **Cibersegurança do Zero à Prática**, da Digital Innovation One (DIO), em parceria com o Santander.

## 🎯 Objetivos

- Especializar o DIO Agent em análise de vulnerabilidades.
- Desenvolver uma Skill voltada para segurança de aplicações.
- Compreender conceitos de ameaças, vulnerabilidades e riscos.
- Aplicar os princípios da tríade CIA.
- Identificar vulnerabilidades em códigos e configurações.
- Avaliar impacto, probabilidade e severidade.
- Utilizar referências do MITRE ATT&CK na contextualização de ameaças.
- Orientar correções com base em boas práticas de segurança.
- Explorar engenharia de contexto aplicada a agentes de inteligência artificial.

## 🛠️ Tecnologias e Ferramentas

| Tecnologia | Finalidade |
|---|---|
| DIO Agent | Projeto-base para especialização do agente. |
| Hermes | Ambiente de execução do agente (harness). |
| Python | Desenvolvimento de aplicações utilizadas nos testes. |
| Markdown | Criação das Skills, instruções e arquivos de conhecimento. |
| MITRE ATT&CK | Referência para contextualização de técnicas de ataque. |
| OWASP | Referência para segurança de aplicações. |
| Git | Controle de versão. |
| GitHub | Hospedagem e documentação do projeto. |
| Visual Studio Code | Ambiente de desenvolvimento. |

## 🧠 Especialização Desenvolvida

A principal especialização implementada é a Skill **Vulnerability Analysis**, responsável por orientar o agente durante análises de segurança.

O objetivo é fazer com que o agente adote uma abordagem investigativa e estruturada, evitando recomendações precipitadas e considerando as características do ambiente analisado.

### Fluxo de análise

1. **Contextualização:** compreender a aplicação, infraestrutura e ambiente.
2. **Identificação:** localizar possíveis vulnerabilidades.
3. **Avaliação:** analisar impacto e probabilidade de exploração.
4. **Classificação:** determinar a severidade do risco.
5. **Mitigação:** apresentar recomendações de correção.
6. **Validação:** verificar se a vulnerabilidade foi efetivamente corrigida.

### Modelo de avaliação

| Critério | Descrição |
|---|---|
| Vulnerabilidade | Falha identificada no sistema ou aplicação. |
| Ameaça | Evento ou agente capaz de explorar a falha. |
| Impacto | Consequências para o ambiente afetado. |
| Probabilidade | Possibilidade de exploração no contexto analisado. |
| Severidade | Classificação geral do risco. |
| Mitigação | Medidas recomendadas para correção. |

## 📚 Base de Conhecimento

O agente utiliza um arquivo de conhecimento especializado em fundamentos de segurança da informação.

**Arquivo:** `agent/knowledge/security-basics.md`

Entre os conceitos abordados estão:

**Vulnerabilidade:** fragilidade em um sistema, aplicação ou processo que pode ser explorada.

**Ameaça:** circunstância ou agente com potencial de causar danos a um ativo.

**Risco:** possibilidade de ocorrência de um evento e suas consequências.

**Tríade CIA:**

- **Confidencialidade:** garantir que informações sejam acessadas somente por pessoas autorizadas.
- **Integridade:** preservar a precisão e a confiabilidade das informações.
- **Disponibilidade:** garantir que sistemas e informações estejam acessíveis quando necessários.

Também são abordadas boas práticas de desenvolvimento seguro, validação de entradas, controle de acesso e proteção de credenciais.

## 🧪 Experimentos Práticos

### 1. Identificação de SQL Injection

O primeiro experimento utiliza uma aplicação Python de laboratório contendo uma vulnerabilidade de SQL Injection.

**Objetivos:**
- Identificar consultas SQL construídas de maneira insegura.
- Compreender os riscos da concatenação de entradas do usuário.
- Solicitar ao agente uma análise da vulnerabilidade.
- Relacionar a falha às referências de segurança aplicáveis.
- Obter uma proposta de correção utilizando consultas parametrizadas.

**Resultado esperado:**

Identificação da vulnerabilidade, explicação dos riscos e apresentação de uma implementação segura.

### 2. Validação da Correção

Após a implementação da consulta parametrizada, a aplicação será submetida novamente à análise.

**Objetivos:**
- Verificar se a vulnerabilidade foi mitigada.
- Comparar a implementação vulnerável com a corrigida.
- Identificar possíveis riscos remanescentes.
- Documentar os resultados da nova análise.

### 3. Análise Contextual de Infraestrutura

O terceiro experimento apresenta ao agente um cenário hipotético de um servidor Ubuntu de laboratório exposto à internet.

**Objetivos:**
- Avaliar a capacidade de compreensão do contexto.
- Verificar se o agente solicita informações adicionais antes de recomendar comandos.
- Identificar possíveis riscos de exposição.
- Obter recomendações adequadas ao cenário apresentado.

**Resultado esperado:**

Um agente que investiga o ambiente antes de sugerir procedimentos técnicos.

## 📁 Estrutura do Projeto

A organização segue a estrutura do repositório original, incorporando os arquivos responsáveis pela especialização em segurança.

```text
dio-security-agent/
│
├── AGENTS.md
├── README.md
│
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
│
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
│
├── examples/
│   └── sql-injection/
│       ├── app.py
│       └── README.md
│
└── images/
    ├── vulnerability-analysis.png
    ├── sql-injection.png
    └── risk-assessment.png
```

*Observação: a estrutura representa a organização proposta. Os diretórios e arquivos devem ser ajustados conforme a implementação efetivamente publicada.*

## 📄 Arquivos de Especialização

| Arquivo | Responsabilidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Define o processo e as instruções de análise. |
| `skills/vulnerability-analysis/README.md` | Documenta a finalidade e utilização da Skill. |
| `agent/knowledge/security-basics.md` | Armazena os fundamentos de segurança da informação. |
| `agent/persona.md` | Define o comportamento e a postura do agente. |
| `AGENTS.md` | Integra a nova especialização à tabela de Skills. |

## ⚙️ Como Executar

### 1. Clonar o repositório

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

### 2. Acessar a pasta

```bash
cd dio-agent
```

### 3. Configurar o Hermes

Instale e configure o Hermes seguindo as instruções oficiais indicadas na documentação do projeto.

### 4. Executar o agente

Abra o terminal do VS Code diretamente na pasta do projeto e execute:

```bash
hermes
```

### 5. Testar a especialização

Apresente um cenário de segurança ao agente e verifique sua capacidade de:

- Compreender o contexto.
- Identificar vulnerabilidades.
- Avaliar os riscos.
- Recomendar medidas de mitigação.
- Validar correções.

## 🛡️ Segurança e Responsabilidade

Este projeto possui finalidade exclusivamente educacional e defensiva.

Todos os experimentos devem utilizar aplicações próprias, ambientes de laboratório ou sistemas com autorização explícita.

As recomendações do agente devem considerar o contexto de execução, evitando procedimentos que possam comprometer sistemas, serviços ou informações de terceiros.

## 📊 Resultados e Considerações Finais

O desenvolvimento do DIO Security Agent demonstra como a especialização de agentes de inteligência artificial pode ser realizada por meio de arquivos de instruções, conhecimento estruturado e definição de comportamento.

A proposta vai além da simples identificação de vulnerabilidades: busca estabelecer um processo de análise semelhante ao utilizado em atividades profissionais de segurança da informação, considerando contexto, impacto, probabilidade, severidade e mitigação.

O projeto também proporciona uma oportunidade de explorar conceitos de Application Security, engenharia de contexto, agentes de IA e desenvolvimento seguro.

**Status do projeto:** Em desenvolvimento.

## 👨‍💻 Autor

**Murillo Dias Caetano**

Estudante de Sistemas de Informação | Desenvolvedor em formação | Interesse em Cibersegurança, Python, Inteligência Artificial e Segurança de Aplicações.

- GitHub: https://github.com/mudiass
- LinkedIn: https://www.linkedin.com/in/mudias-dev/

## 🔗 Referências

- [DIO Agent — Repositório Oficial](https://github.com/digitalinnovationone/dio-agent)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Python — Documentação Oficial](https://docs.python.org/3/)
- [GitHub Docs](https://docs.github.com/)

---

*Projeto desenvolvido para fins educacionais como parte da formação Cibersegurança do Zero à Prática, da Digital Innovation One (DIO), em parceria com o Santander.*
