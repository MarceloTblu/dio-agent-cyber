# Laboratório local de testes

Arquivos usados para validar na prática o fluxo da skill `vulnerability-analysis`:

- `app_vulneravel.py`: login simples com `sqlite3` concatenando usuário e senha direto na query (código intencionalmente falho, só para estudo local).
- `app.py`: versão corrigida com consulta parametrizada (`?`) e hash `PBKDF2-HMAC-SHA256` com salt.
- `test_sql_injection.py`: testes automatizados em banco em memória (`:memory:`) que comprovam o bypass na versão vulnerável e o bloqueio na versão corrigida.
- `cenario_ubuntu_lab.md`: segundo cenário de estudo (configuração de servidor Ubuntu de laboratório) usado para testar perguntas de contexto e comparação de severidade no mesmo formato.

## Como rodar os testes

Dentro da pasta raiz do projeto (`dio-agent-cyber`), execute:

```bash
python -m unittest discover -s lab -v
```
