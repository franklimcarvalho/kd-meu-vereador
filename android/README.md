# KD MEU VEREADOR — app Android (APK)

App Android instalável do KD MEU VEREADOR. Ele abre direto na tela
inicial/menu principal e carrega o site ao vivo
(https://franklimcarvalho.github.io/kd-meu-vereador/), com o menu
principal sempre fixo no topo da página — assim o APK sempre mostra a
versão atualizada do site, sem precisar reinstalar.

- Só permissão de internet. Sem rastreamento e sem dados pessoais.
- Links oficiais fora do domínio do site abrem no navegador do celular.
- Botão voltar: volta na página; na tela inicial, sai do app.
- Sem internet, mostra tela de erro com botão "Tentar de novo".

O APK (debug, instalável) é gerado pelo GitHub Actions em
`.github/workflows/build-apk.yml` (Gradle 8.5 + JDK 17, sem wrapper no
repositório) e publicado como artefato `kd-meu-vereador-apk`.
