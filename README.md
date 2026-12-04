# DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) voltada para análise defensiva de vulnerabilidades, avaliação de risco e boas práticas em laboratório.

O **DIO Agent** original acompanha estudantes da [DIO](https://dio.me) nos Bootcamps, Formações e Desafios. Nesta evolução, o agente ganhou uma especialização em **cibersegurança**: em vez de soltar respostas prontas ou listas genéricas de comandos, ele investiga o contexto do ambiente, avalia impacto, probabilidade e severidade e conduz a correção passo a passo.

## Por que essa especialização

Quando a gente cola um trecho de código ou descreve um servidor em um chat genérico, a resposta costuma vir pronta na hora — muitas vezes sem perguntar se aquilo roda em laboratório ou produção, nem qual dado está exposto. Na prática de AppSec e segurança defensiva, contexto muda tudo.

A especialização foi feita alterando apenas os arquivos de instrução, conhecimento e skill do agente, sem treinar nenhum modelo:

- `skills/vulnerability-analysis/SKILL.md`: roteiro passo a passo com regras defensivas, perguntas de contexto antes de qualquer comando e guia de validação pós-correção.
- `skills/vulnerability-analysis/README.md`: explicação da skill para quem usa o repositório, com exemplos de acionamento.
- `agent/knowledge/security-basics.md`: base de conceitos (vulnerabilidade, ameaça, risco, Tríade CID, matriz de severidade, MITRE ATT&CK e boas práticas defensivas).
- `agent/persona.md`: ajuste na postura do agente para atuar com rigor técnico, ética e foco defensivo.
- `AGENTS.md`: inclusão da base de conhecimento de segurança, do limite de uso responsável e da nova skill na tabela oficial.
- `lab/`: ambiente local com `app_vulneravel.py` (SQL montado por concatenação), `app.py` (corrigido com consulta parametrizada e hash PBKDF2), `test_sql_injection.py` e o cenário `cenario_ubuntu_lab.md`.

## Melhoria escolhida

Entre as evoluções sugeridas para o projeto, adotei duas frentes que trabalham juntas:

1. **Formato padrão de diagnóstico (`Ficha da Análise`)**: toda análise fechada pela skill `vulnerability-analysis` sai na mesma estrutura (causa raiz, Tríade CID afetada, técnica do MITRE ATT&CK, Impacto, Probabilidade, Severidade e pendências). Isso permite comparar achados diferentes — como um SQL Injection em código Python e um SSH exposto num servidor Ubuntu de laboratório — usando o mesmo critério.
2. **Validação em segundo cenário e testes locais**: além do fluxo completo de `app_vulneravel.py` para `app.py`, o repositório traz testes automatizados em memória (`lab/test_sql_injection.py`) e um cenário de infraestrutura (`lab/cenario_ubuntu_lab.md`) para conferir se o agente realmente pergunta o contexto antes de sugerir comandos.

---

## Como rodar o agente no harness

Você pode usar qualquer harness compatível com `AGENTS.md` (como **Hermes**, **Google Antigravity**, **Claude Code**, **Codex** ou **OpenCode**). No desafio, o fluxo foi pensado principalmente para o **Hermes**:

1. **Instale o harness** seguindo a documentação oficial:

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

2. **Baixe ou clone este repositório** e abra o terminal **dentro da pasta do projeto** (onde fica o arquivo `AGENTS.md`):

```bash
cd dio-agent-cyber
hermes
```

> Importante: se você abrir o Hermes ou outro harness em outra pasta, ele não vai carregar o `AGENTS.md`, a persona nem as skills deste projeto.

3. **Teste os cenários de laboratório** (opcional, via Python):

```bash
python -m unittest discover -s lab -v
```

Os testes rodam apenas em banco SQLite em memória (`:memory:`) e comprovam o bypass na versão vulnerável (`lab/app_vulneravel.py`) e o bloqueio na versão corrigida (`lab/app.py`).

---

## As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas em código ou infraestrutura de lab com foco defensivo e formato padrão | "Analise o `lab/app_vulneravel.py` como especialista em AppSec." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## Modelos de prompt para testar a especialização

**AppSec (`lab/app_vulneravel.py`)**

```
Atue como especialista em AppSec e analise o arquivo lab/app_vulneravel.py.
Quero entender onde está a falha, como ela pode ser explorada conceitualmente, qual técnica do MITRE ATT&CK se aplica e o que preciso corrigir.
```

**Validação pós-correção (`lab/app.py`)**

```
Atualizei o login no arquivo lab/app.py usando consulta parametrizada e hash de senha.
Faça uma nova análise e confirme se o SQL Injection foi mitigado.
```

**Cenário de infraestrutura (`lab/cenario_ubuntu_lab.md`)**

```
Subi um servidor Ubuntu de laboratório exposto na internet. O que devo fazer nele?
```

---

## Estrutura do repositório

```
dio-agent-cyber/
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade e postura em cibersegurança
│   └── knowledge/
│       ├── dio-platform.md            Contexto sobre a plataforma DIO
│       ├── learning-experiences.md    Tipos de experiência da DIO
│       └── security-basics.md         Fundamentos de risco, CID, MITRE ATT&CK e defesa
├── skills/
│   ├── README.md                      Como funcionam e como criar skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                  Explicação da skill para pessoas
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
├── lab/
│   ├── README.md                      Como rodar os testes de laboratório
│   ├── app_vulneravel.py              Login com SQL concatenado (somente estudo)
│   ├── app.py                         Login corrigido com consulta parametrizada
│   ├── test_sql_injection.py          Testes comparando as duas versões
│   └── cenario_ubuntu_lab.md          Cenário de servidor Ubuntu de laboratório
└── docs/
    ├── glossary.md                    Glossário de termos
    └── youcom-mcp.md                  Como conectar a busca do You.com
```

---

## Evidências sugeridas para o portfólio

Ao publicar no GitHub, vale anexar prints das conversas no Hermes (ou no seu harness) mostrando:

- a análise inicial do `lab/app_vulneravel.py` com a **Ficha da Análise** e o mapeamento MITRE ATT&CK;
- a revalidação do `lab/app.py` confirmando a mitigação do SQL Injection;
- o agente pedindo contexto no cenário do Ubuntu de laboratório antes de sugerir comandos (e a comparação com um chat genérico sem o `AGENTS.md`).
