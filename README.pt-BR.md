# CircuitForge — Technical Showcase

CircuitForge é uma demonstração experimental de pesquisa do PAVI Lab sobre descrições de circuitos por código e prévias geradas. Esta versão pública é uma galeria estática, não a aplicação histórica completa.

## Demonstração online

https://elitoow.github.io/circuitforge/

## Escopo

- Resume o histórico A0.1–A0.4 e a comparação B.06/C.06.
- Inclui uma renderização nova de um exemplo genérico de LED.
- Exclui código histórico, pinagem, toolchain, dependências, renders históricos, imagens PCB e arquivos de fabricação.
- Não possui backend nem solicitações externas em runtime.

A imagem utiliza símbolos schematic-symbols 0.0.251, sob aviso MIT. Consulte THIRD_PARTY_NOTICES.md.

## Execução

Sirva a raiz com servidor HTTP estático, por exemplo usando http.server do Python na porta 8000, e abra localhost:8000. Em subdiretório, a página é testada em /circuitforge/. Python não é backend necessário.

## Limitações

Não é editor EDA completo, simulador elétrico, ECU ou projeto validado. Não houve validação elétrica, térmica, EMC, ERC independente, fabricação ou teste de hardware. O autorroteamento A0.4 não terminou; a orientação de J2_SD permanece inferida. Não fabrique, energize ou instale circuitos exibidos.

## Proveniência e assistência de IA

O proprietário relata que Codex gerou a maior parte do código sob sua orientação. O acervo não permite atribuir linha a linha. Os Termos da OpenAI dizem que, entre usuário e OpenAI e conforme a lei aplicável, o usuário é titular do output; isso não libera material de terceiros nem garante exclusividade. Consulte docs/PROVENANCE.md.

## Licença

MIT aplica-se somente ao código e documentação próprios autorizados. Permanecem os avisos de terceiros; MIT não se estende aos materiais históricos excluídos.
