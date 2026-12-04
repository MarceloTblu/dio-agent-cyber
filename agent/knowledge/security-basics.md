# Fundamentos de segurança para o agente

Referência rápida para apoiar análises de código, configuração e infraestrutura sem perder o foco no essencial.

## Vulnerabilidade, ameaça e risco

Esses três termos costumam aparecer juntos, mas não são sinônimos:

- **Vulnerabilidade:** é uma fraqueza no código, na configuração ou no processo que pode ser explorada. Exemplo: montar uma consulta SQL concatenando o texto digitado no login.
- **Ameaça:** é o agente ou evento capaz de explorar essa fraqueza, de propósito ou por acidente. Exemplo: alguém automatizando tentativas de SQL Injection na tela de login.
- **Risco:** é a combinação do estrago possível (impacto) com a chance de isso acontecer (probabilidade). Uma falha grave num sistema isolado de testes tem risco diferente da mesma falha numa API aberta para a internet.

Na prática, a gente não olha só para a falha isolada: olha para o contexto em que ela está exposta.

## Tríade CID (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto precisa responder o que pode ser quebrado:

- **Confidencialidade:** garantir que só quem tem permissão consiga ver a informação. Quebra comum: vazamento de dados de usuários ou leitura indevida do banco.
- **Integridade:** garantir que os dados e o comportamento do sistema não sejam alterados sem autorização. Quebra comum: burlar um login, alterar saldo ou modificar arquivos no servidor.
- **Disponibilidade:** garantir que o sistema continue funcionando para quem precisa usar. Quebra comum: travar o banco com requisições pesadas ou derrubar um serviço exposto.

## Critério de avaliação: Impacto, Probabilidade e Severidade

Para comparar casos diferentes com a mesma régua, avalie primeiro impacto e probabilidade em separado:

- **Impacto:** o que se perde se a falha for explorada (dados expostos, acesso administrativo, parada do serviço).
  - *Baixo:* afeta dados não sensíveis ou exige acesso prévio alto sem ganho relevante.
  - *Médio:* expõe dados limitados ou afeta parte das funções sem controle total.
  - *Alto:* compromete dados sensíveis, contas privilegiadas ou funções centrais da aplicação.
  - *Crítico:* dá acesso amplo ao sistema, ao banco inteiro ou permite execução remota sem autenticação.
- **Probabilidade:** o quão fácil e provável é a exploração naquele contexto.
  - *Baixa:* depende de acesso interno restrito ou condições muito específicas.
  - *Média:* exige algum acesso prévio ou conhecimento do ambiente, mas é reproduzível.
  - *Alta:* o ponto de entrada está exposto (ex.: internet pública ou login aberto) e a exploração é direta.

A **severidade** cruza esses dois lados:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |

## MITRE ATT&CK

O MITRE ATT&CK é uma base pública que organiza táticas e técnicas usadas em ataques reais. Citar a técnica correspondente ajuda a ligar uma falha pontual ao comportamento que um atacante usaria na prática.

Exemplos comuns em estudos iniciais:

- **T1190 (Exploit Public-Facing Application):** exploração de falha em aplicação acessível pela rede ou internet, como SQL Injection no login.
- **T1078 (Valid Accounts):** uso de credenciais válidas (padrão, vazadas ou obtidas por falha) para entrar no sistema.
- **T1110 (Brute Force):** tentativa repetida de adivinhar senhas em serviços expostos, como SSH aberto sem limite de tentativas.

Só cite uma técnica quando ela realmente se encaixar no cenário descrito.

## Boas práticas defensivas

- **Separe código de dados:** no acesso a banco, use consultas parametrizadas (*prepared statements*) em vez de concatenar strings.
- **Valide e trate entradas no servidor:** nunca confie só na validação do navegador ou da interface.
- **Menor privilégio:** cada usuário, conta de banco ou processo deve ter apenas as permissões mínimas para trabalhar.
- **Reduza a superfície exposta:** não deixe portas administrativas (como SSH ou banco de dados) abertas para toda a internet sem necessidade.
- **Proteja credenciais:** senhas não devem ficar em texto puro no código nem no banco; use hash adequado (como `scrypt`, `bcrypt` ou `PBKDF2`) com salt.
- **Escopo autorizado sempre:** testes e simulações devem rodar apenas em código próprio ou ambiente de laboratório controlado.
