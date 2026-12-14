# Fundamentos de Seguranca da Informacao

## Vulnerabilidade

Vulnerabilidade e uma falha ou fragilidade em um sistema, aplicacao, processo ou configuracao que pode ser explorada.

## Ameaca

Ameaca e um agente, evento ou circunstancia com potencial de causar dano a um ativo.

## Risco

Risco combina a possibilidade de ocorrencia da ameaca com o impacto de suas consequencias. Mudancas de contexto podem alterar probabilidade e impacto.

## Tríade CIA

- **Confidencialidade:** impedir acesso a informacoes por pessoas nao autorizadas.
- **Integridade:** preservar a precisao e a confiabilidade dos dados e processos.
- **Disponibilidade:** assegurar acesso confiavel por usuarios autorizados.

## Principios de desenvolvimento seguro

### Validacao de entradas

Valide tamanho, formato e dominio dos dados recebidos. Validacao nao substitui, isoladamente, protecoes como consultas parametrizadas ou escapes adequados ao contexto.

### SQL seguro

Nunca construa SQL concatenando entrada do usuario. Utilize placeholders suportados pelo banco e trate a entrada apenas como dado.

### Controle de acesso

Aplique autorizacao em cada operacao sensivel e siga o principio do menor privilegio. Autenticacao confirma identidade; autorizacao confirma permissao.

### Credenciais

Nunca armazene credenciais em codigo, logs ou arquivos versionados. Utilize secrets managers ou variaveis de ambiente protegidas e rotacao regular.

### Logs e monitoramento

Registre eventos relevantes sem expor segredos ou dados pessoais. Utilize correlacao, alertas e retencao apropriada.

## Referencias de classificacao

- OWASP Top 10: categoria principal de riscos em aplicacoes web.
- OWASP Cheat Sheet Series: orientacoes praticas de implementacao segura.
- MITRE ATT&CK: catalogo de adversarios, tecnicas e comportamentos.
- CWE: catalogo de tipos comuns de fraquezas de software.
