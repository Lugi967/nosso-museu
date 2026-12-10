# Como contribuir

Contribuições pelo Godot são bem-vindas, inclusive de quem não tem acesso de escrita ao repositório.

1. Faça um **fork** no GitHub e clone seu fork.
2. Crie uma branch (`git switch -c minha-melhoria`).
3. Importe `jogo-museu/project.godot` no Godot **4.5.1 Standard**.
4. Edite e confira visualmente com F5. Preserve a intenção do presente, fotos, mensagens e caminhos entre os mapas.
5. Rode os comandos de validação do README.
6. Faça commit e push da sua branch e abra um PR para `Lugi967/nosso-museu:main`.

Descreva o que mudou, como testou e inclua capturas quando houver mudanças visuais. Não envie `.godot/`, logs, executáveis, exports, credenciais ou arquivos pessoais novos sem autorização.

## Integração automática

Uma varredura automática procura PRs abertos a cada 15 minutos e solicita a importação e o smoke test do Godot em um ambiente temporário sem segredos e com token somente de leitura. O workflow confiável vem da branch principal e recebe o SHA exato do PR como parâmetro; isso também permite validar forks novos sem aprovação manual de execução. Um job separado em outro ambiente, que não executa código do PR, integra o SHA validado quando os testes terminam com sucesso. A varredura também retenta a integração de PRs já validados.

PRs de qualquer autor participam desse fluxo. Não há aprovação humana obrigatória. PRs em rascunho, com conflitos ou com falhas ficam abertos para correção. Atualizar a branch dispara outra validação. As configurações do GitHub ou limites do serviço podem interromper a automação; nesses casos, consulte a aba Actions.

Antes de começar outra contribuição, sincronize seu fork com `main`. Trabalhe em uma branch para manter a `main` local livre para receber atualizações.
