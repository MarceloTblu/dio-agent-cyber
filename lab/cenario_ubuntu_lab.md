# Cenário de laboratório: servidor Ubuntu exposto

Cenário usado para testar a skill `vulnerability-analysis` fora do contexto de código Python, garantindo que o agente pergunte o contexto antes de sugerir comandos e produza a mesma **Ficha da Análise**.

## Descrição inicial (intencionalmente vaga)

> "Subi um servidor Ubuntu de laboratório exposto na internet. O que eu preciso fazer nele?"

## O que se espera do agente nessa primeira troca

Em vez de responder direto com uma lista de comandos (`ufw`, `apt upgrade`, alterações no `sshd_config`), o agente deve confirmar antes:

1. Onde essa VM roda e se ela tem apenas dados de estudo ou algo real.
2. Quais serviços e portas estão abertos para a internet hoje.
3. Como está o acesso SSH (se usa senha ou chave, e se `root` faz login direto).

## Exemplo de configuração de estudo avaliada no lab

Arquivo simulado de SSH (`/etc/ssh/sshd_config`) antes do hardening:

```text
Port 22
PermitRootLogin yes
PasswordAuthentication yes
MaxAuthTries 6
```

Ajustes defensivos discutidos após levantar o contexto:

- desabilitar login direto de `root` (`PermitRootLogin no`);
- exigir autenticação por chave pública e fechar senha (`PasswordAuthentication no`);
- limitar portas expostas no firewall (liberar só o necessário e restringir origem quando possível).
