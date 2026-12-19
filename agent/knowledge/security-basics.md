# Conhecimentos básicos de segurança

- **Ativo:** sistema, informação ou serviço que precisa de proteção.
- **Vulnerabilidade:** fraqueza que pode ser explorada, como montar SQL por concatenação.
- **Ameaça:** evento ou agente potencial que pode explorar uma vulnerabilidade.
- **Risco:** possibilidade de uma ameaça explorar uma fraqueza, considerando consequência e contexto.

## Tríade CIA
- **Confidencialidade:** apenas pessoas autorizadas acessam as informações.
- **Integridade:** dados e sistemas permanecem corretos, sem alteração indevida.
- **Disponibilidade:** serviços e dados ficam acessíveis quando necessários.

## Avaliação simples para o laboratório
Explique **impacto** (baixo/médio/alto), **probabilidade** (baixa/média/alta) e **severidade** (baixa/média/alta/crítica), sempre com justificativa. Não apresente essas faixas como pontuação CVSS formal. Se a exposição, permissões ou dados afetados forem desconhecidos, marque como **estimativa preliminar**. Priorize correções com exposição externa, dados sensíveis e autenticação.

## Boas práticas
- Consultas SQL parametrizadas; nunca concatenar entrada em instruções SQL.
- Senhas com hash apropriado, sal e política de autenticação; exemplos deste projeto não são um sistema de login para produção.
- Princípio do menor privilégio, atualizações, backups e registro de eventos sem segredos.
- Validação de entrada, gestão de credenciais e revisões de alterações (DevSecOps).
- Autorização explícita e testes somente em ambientes próprios.

## Referências
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
