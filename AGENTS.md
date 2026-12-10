# Instruções para trabalhar neste projeto

- O projeto Godot está em `jogo-museu/`; use Godot 4.5.1 Standard.
- Antes de apresentar ou abrir a versão mais recente, execute `git fetch origin` e confira `origin/main`. Atualize com fast-forward quando não houver alterações locais. Não descarte trabalho local nem use reset/clean para atualizar.
- Informe quando a cópia estiver offline, divergente ou com mudanças locais; não apresente uma cópia antiga como atualizada.
- Preserve as fotos e o conteúdo pessoal do presente. Não publique arquivos pessoais adicionais nem credenciais.
- Para mudanças no jogo, execute importação headless e o smoke test documentado no README, além de inspeção visual quando necessário.
- Nunca execute código de PR com tokens de escrita ou segredos. A integração automática deve usar metadados e SHA exato validado, sem checkout do PR no job privilegiado.
