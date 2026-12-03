# Audit of stage M1 (Auditoria da etapa M1)

**Paper (open access, English and Portuguese):** https://doi.org/10.5281/zenodo.24785071

This repository publishes stage M1, the first architecture of an agentic AI system for automated research in nuclear fusion that runs on a local LLM. I audited that architecture and published the audit as a preprint on December 3, 2026. The paper reports what I fixed, what I reduced and what I measured, including what did not improve. This folder is the public copy of that audit.

Versão em português mais abaixo.

## What is here

| Folder | Content |
|---|---|
| `artigo/` | The paper in English (`en/`) and Portuguese (`pt/`): the approved text in Markdown, the PDF published on Zenodo, and the source text in which every number is a marker for a fact. |
| `produto/` | The product sheet, in Portuguese, which describes the service using only measured facts. |
| `fatos/` | The facts behind every number in the paper and in the product sheet, each with its source and method; the closed list of passages that contain digits without being facts (reference numbers and the model name); the renderer that fills the markers in the private repository, kept for reference; and `reconstruir_textos.py`, which rebuilds the published texts from their sources and the facts. |

`PROVENIENCIA.json` lists each file in this folder with its origin and SHA-256 fingerprint, and `SHA256SUMS` lets anyone check them.

## What is not here, and why

The code of the system and of its new architecture, the step and verification programs, server material, signed decisions, conversations between the AI assistants and raw measurement data stay private. So does everything protected by the blinding rules, which keep the reference answer away from the AI agents that do the research. This material is my intellectual property and part of a system still in use. The scientific result of the audited run is not in any file.

## How to check

```
cd auditoria
sha256sum -c SHA256SUMS
python3 fatos/reconstruir_textos.py
```

The second command checks every file against its fingerprint. The third rebuilds the paper in both languages and the product sheet from their sources and `fatos/fatos.json`, and confirms that the result is identical to the published files.

## Contact

For more details, collaboration or access requests, write to **crvenergia@gmail.com**.

## How to cite

Correa, J. Y. S. (2026). *Auditing an agentic AI system for automated nuclear fusion research with a local LLM: what I fixed, what I reduced and what I measured* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.24785071

## License

Same as the rest of this repository: texts under CC BY 4.0 ([`LICENSE-CC-BY-4.0.txt`](../LICENSE-CC-BY-4.0.txt)) and code under Apache 2.0 ([`LICENSE`](../LICENSE)).

---

## Em português

**Artigo (acesso aberto, em inglês e português):** https://doi.org/10.5281/zenodo.24785071

Este repositório publica a etapa M1, a primeira arquitetura de um sistema de IA agêntica para pesquisa automatizada em fusão nuclear, que roda com um LLM local. Fiz a auditoria dessa arquitetura e a publiquei como preprint em 03/12/2026. O artigo mostra o que corrigi, o que reduzi e o que medi, inclusive o que não melhorou. Esta pasta é a cópia pública dessa auditoria.

- **O que está aqui:** o artigo em inglês e em português (texto aprovado, PDF publicado no Zenodo e texto-fonte em que cada número é um marcador de fato), a folha de produto, os fatos que preenchem cada número dos textos, com fonte e método, e um programa que reconstrói os textos publicados a partir deles.
- **O que não está aqui:** o código do sistema e da arquitetura nova, os programas de passos e de verificação, o material do servidor, as decisões assinadas, as conversas entre os assistentes de IA e os dados brutos de medição. Também fica fora tudo o que as regras de cegamento protegem: são as regras que mantêm a resposta de referência longe dos agentes de IA que fazem a pesquisa. Esse material é minha propriedade intelectual e faz parte de um sistema em uso. O resultado científico da corrida não está em nenhum arquivo.
- **Como conferir:** dentro desta pasta, `sha256sum -c SHA256SUMS` confere cada arquivo, e `python3 fatos/reconstruir_textos.py` reconstrói os três textos e confirma que são idênticos aos publicados.
- **Contato:** para mais detalhes, colaboração ou pedidos de acesso, escreva para **crvenergia@gmail.com**.
- **Licença:** a mesma do restante do repositório: textos em CC BY 4.0 e código em Apache 2.0.
