# Laboratorio: SQL Injection

Esta aplicacao de laboratorio demonstra a diferenca entre concatenacao de SQL e consultas parametrizadas.

## Executar

```bash
python app.py --mode vulnerable --username "alice"
python app.py --mode secure --username "alice"
```

No modo vulneravel, uma entrada como `"' OR 1=1 --"` pode alterar a consulta e retornar usuarios indevidamente. Use esse payload apenas no banco temporario criado pela aplicacao.

## Correcao

A implementacao segura utiliza um placeholder `?` do SQLite. A entrada do usuario passa a ser tratada como dado, nao como parte da consulta SQL.

```python
query = "SELECT username, role FROM users WHERE username = ?"
connection.execute(query, (username,))
```

## Validacao

Compare os dois modos com o mesmo usuario. Depois, execute o mesmo payload nos modos vulneravel e seguro e confirme que somente o primeiro modifica o comportamento da consulta.
