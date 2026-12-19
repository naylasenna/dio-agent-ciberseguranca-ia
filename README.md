# 🔐 DIO Agent | Mentor de Cibersegurança e IA

Projeto de estudo do bootcamp DIO + Santander. A ideia foi especializar um agente com arquivos Markdown para ele agir como mentor de **AppSec**, perguntando o contexto antes de recomendar comandos e explicando correção de vulnerabilidades de forma clara.

> **Sobre a origem:** projeto independente de especialização inspirado no repositório [DIO Agent](https://github.com/digitalinnovationone/dio-agent). O clone completo do repositório original não foi incorporado neste pacote. Para manter todas as demais skills originais, integre estes arquivos ao repositório base, preservando o conteúdo existente de `AGENTS.md` e `agent/persona.md`.

## 🎯 O que eu criei e por quê

Criei a skill `vulnerability-analysis` para analisar uma vulnerabilidade além de simplesmente apontar o erro. O agente deve levantar contexto, separar evidência de hipótese, avaliar impacto, probabilidade e severidade, sugerir correção e orientar revalidação.

Minha melhoria escolhida foi **um formato padronizado de relatório de risco**, que ajuda a comparar problemas e incentiva revisões antes de mudanças serem publicadas (DevSecOps).

## 📁 Arquivos importantes

- `skills/vulnerability-analysis/SKILL.md`: instruções da nova habilidade, com `name` e `description`.
- `skills/vulnerability-analysis/README.md`: explicação para pessoas.
- `agent/knowledge/security-basics.md`: conceitos, tríade CIA e boas práticas.
- `agent/persona.md`: persona com postura defensiva e perguntas antes de comandos.
- `AGENTS.md`: entrada da skill na tabela e regras para o harness.
- `examples/app.py`: exemplo **intencionalmente vulnerável** com concatenação de SQL.
- `examples/app_corrigido.py`: mesma ideia com consulta parametrizada.
- `examples/test_login.py`: teste automatizado só com SQLite em memória.
- `docs/RELATORIO-EXEMPLO.md`: análise demonstrativa do caso, não atribuída ao Hermes.
- `docs/PROMPTS-PARA-PRINTS.md`: prompts para captar evidências reais.

## ▶️ Como rodar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation) e configure o provedor/modelo conforme o instalador.
2. Abra **a pasta raiz deste projeto** no VS Code (a que tem `AGENTS.md`).
3. Abra o terminal integrado nessa pasta e rode `hermes`.
4. Peça: `Leia o AGENTS.md, a persona e a skill vulnerability-analysis. Analise o arquivo examples/app.py como um laboratório autorizado de AppSec.`
5. Depois, use os prompts em `docs/PROMPTS-PARA-PRINTS.md`, salvando capturas da interação real.

**Atenção:** um harness pode exigir configuração específica para ler instruções do projeto. Confira se ele reconheceu a skill, consultando o comportamento do agente.

## 🧪 Como provar a correção tecnicamente

Não precisa instalar bibliotecas extras. Com Python 3, execute na raiz do projeto:

```bash
python -m unittest discover -s examples -p "test_*.py" -v
```

Os três testes verificam login comum, demonstração didática da falha no código vulnerável e tratamento seguro da entrada no código corrigido. O código usa banco em memória, **sem acessar rede**. Nunca use `app.py` em produção.

## 🛡️ Exemplo de análise

- **Problema:** SQL Injection porque o código concatena os dados digitados em uma consulta SQL.
- **Risco:** em uma aplicação real, poderia afetar autenticação e dados.
- **Correção:** uso de parâmetros `?` do SQLite e valores enviados separadamente.
- **MITRE ATT&CK:** técnica [T1190](https://attack.mitre.org/techniques/T1190/) apenas quando a aplicação vulnerável é pública; não é um identificador exclusivo de SQL Injection.
- **Resultado:** a verificação local está documentada nos testes; uma varredura do Hermes e os prints só podem ser confirmados quando o agente for executado.

Leia a [análise do laboratório](docs/RELATORIO-EXEMPLO.md).

## 📸 Evidências para a entrega

1. Print da conversa do Hermes analisando `examples/app.py`.
2. Print da conversa do Hermes revisando `examples/app_corrigido.py`.
3. Print do Hermes perguntando contexto sobre o Ubuntu **antes de sugerir comandos**.
4. Opcional: print do terminal com os testes passando.

Os prompts estão em `docs/PROMPTS-PARA-PRINTS.md`. Guarde as imagens em `docs/evidencias/` e adicione ao README depois de capturar.

## ✅ Checklist

- [x] Skill criada com `name`, `description` e README.
- [x] Conhecimento, persona e tabela de skills preparados.
- [x] Exemplos de SQL vulnerável e corrigido com teste local.
- [x] Melhoria de relatório padronizado descrita.
- [ ] Hermes executado pela estudante e prints reais capturados.
- [ ] Repositório público criado na conta pessoal e link enviado na DIO.

## 📚 Referências

- [Repositório base DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Hermes, instalação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
- [OWASP, prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

Feito para aprender fazendo. 🚀
