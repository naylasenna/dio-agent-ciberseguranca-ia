# Relatório demonstrativo de AppSec (análise estática)

> **Importante:** esta avaliação foi escrita a partir do código de laboratório e não é a saída real do Hermes. Testes automatizados locais estão em `examples/test_login.py`.

- **Contexto e autorização:** exemplo SQLite local, criado para estudo, sem acesso a sistemas externos.
- **Evidências e limitações:** em `examples/app.py`, entradas `usuario` e `senha` são concatenadas na SQL. Não houve varredura de sistemas ou validação em produção.
- **Vulnerabilidade / ameaça:** SQL Injection. Uma entrada pode ser interpretada como parte da consulta, permitindo contornar a condição de login no exemplo.
- **Impacto (CIA):** confidencialidade e integridade podem ser afetadas; disponibilidade depende do uso e privilégios, que não foram avaliados.
- **Probabilidade:** alta no laboratório, pois a entrada é concatenada diretamente.
- **Impacto:** alto **potencial** se o padrão fosse usado em autenticação real; no laboratório, é limitado a dados fictícios.
- **Severidade estimada:** alta, **preliminar** para cenário hipotético de aplicação exposta, sem CVSS formal.
- **MITRE ATT&CK:** T1190, Exploit Public-Facing Application, **apenas se** o aplicativo estiver exposto publicamente. SQL Injection é a vulnerabilidade; T1190 é a técnica contextual.
- **Correção recomendada:** substituir concatenação por `?` em `examples/app_corrigido.py`. Em produção, usar hash de senhas e outras proteções de autenticação.
- **Como validar em laboratório:** `python -m unittest discover -s examples -p "test_*.py" -v`.
- **Pendências e próximo passo:** captar prints genuínos da execução do Hermes, se disponíveis, e fazer avaliação do sistema real antes de afirmar que está seguro.

## Revisão após a correção
O exemplo corrigido usa `conn.execute(sql, (usuario, senha))`: a entrada passa como parâmetro. O teste local confirma que uma entrada especial de laboratório deixa de alterar a estrutura da consulta. **Isso não comprova ausência de outras falhas.**
