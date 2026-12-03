# Valorizador de Plantas

Transforma o PDF da planta (exportado do CAD **com as camadas**) na planta valorizada (JPG).

## Como usar
1. Abra `Valorizador.exe`. Uma janela preta aparece e o navegador abre sozinho.
2. Envie o PDF da planta (um só arquivo, com paredes, móveis, textos e cotas) ou use "Escolher a pasta da planta". Escolha o estilo do projeto e clique em "Analisar planta".
3. Revise as ilhas com borda tracejada (ferramentas Piso, Tapete, Móvel, Parede). "Manter sugestões" aceita todas; "Auto-corrigir" sugere correções pequenas que você pode desfazer.
4. Clique em "Gerar planta valorizada". O JPG é salvo na pasta da planta (se escolhida) e também em `Documents\Valorizador`.
5. Para encerrar, feche a janela preta.

O PDF precisa manter as camadas do CAD com os nomes usados no escritório: `ARQ-BAS-ALV` (paredes), `ARQ-BAS-MOB`, `ARQ-BAS-SAN`, `ARQ-BAS-VAZ` etc. O app separa sozinho as camadas que só têm texto (nomes de ambiente, cotas).

## Como gerar o executável
- Pelo GitHub: suba esta pasta num repositório (Add file → Upload files → Commit), abra a aba Actions, execute "Gerar executavel Windows" e baixe o arquivo Valorizador-Windows.
- Na sua máquina: instale o Python 3.12 e dê duplo-clique em `build_windows.bat`.

As versões das bibliotecas em `requirements.txt` são fixas de propósito (mesma entrada = mesma saída). Não troque sem medir em todas as plantas.
