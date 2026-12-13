# Monitoramento da Qualidade da Pintura

**Demonstração:** Script Python local com exemplos TXT sintéticos.

**Validações:** [GitHub Actions](https://github.com/pedrodenadai29/controle-qualidade-pintura/actions)

Ferramenta Python de análise de qualidade para registrar medições de pintura por veículo e turno, manter históricos separados para dia e noite e gerar gráficos de evolução com limites e faixas de referência. A publicação utiliza dados sintéticos de demonstração.

## Funcionalidades

- Registro manual de medições no terminal.
- Exclusão de registros pelo comando `remover`.
- Armazenamento separado dos turnos DIA e NOITE em arquivos TXT.
- Gráfico independente por turno, com uma série por veículo.
- Destaque do maior e do menor valor.
- Linhas de referência e faixa ideal configuradas no código.
- Exportação dos gráficos em PNG com resolução de 600 DPI.

## Arquivos do projeto

| Arquivo | Finalidade |
| --- | --- |
| [PINTURA-DIA-E-NOITE.py](PINTURA-DIA-E-NOITE.py) | Entrada, atualização dos dados e geração dos gráficos. |
| [DADOS-PINTURA-DIA.txt](DADOS-PINTURA-DIA.txt) | Exemplo sintético do turno DIA. |
| [DADOS-PINTURA-NOITE.txt](DADOS-PINTURA-NOITE.txt) | Exemplo sintético do turno NOITE. |

## Requisitos e execução

Requisitos: Python 3.8 ou superior, Pandas, Matplotlib e NumPy. Abra um terminal na pasta do projeto:

~~~bash
python -m pip install -r requirements.txt
python PINTURA-DIA-E-NOITE.py
~~~

O programa solicita entradas em um terminal interativo.

### Configuração dos caminhos

| Variável de ambiente | Finalidade | Padrão |
| --- | --- | --- |
| `PINTURA_DIRETORIO` | Pasta dos arquivos TXT de entrada | Pasta do script |
| `PINTURA_SAIDA` | Pasta dos gráficos e cópias | Subpasta `dados/` do diretório de entrada |

Não é necessário alterar caminhos absolutos no código. Os nomes antigos `DADOS_PINTURA_DIA.txt` e `DADOS_PINTURA_NOITE.txt` continuam aceitos e têm prioridade se existirem na pasta de entrada.

## Formato e registro dos dados

Cada linha dos arquivos TXT segue o padrão:

~~~text
DD/MM/AAAA, Veículo, Métrica
~~~

Para adicionar um registro, informe a linha no terminal. A data deve ser válida, o veículo não pode estar vazio e a métrica deve ser um número finito. Registros inválidos na leitura do histórico são sinalizados pela linha, sem serem descartados silenciosamente. Para remover, use:

~~~text
remover DD/MM/AAAA, Veículo, Métrica
~~~

Pressione Enter sem digitar uma linha para encerrar a entrada do turno DIA e avançar para NOITE. Pressione Enter novamente para finalizar a entrada e gerar os gráficos.

## Critérios atualmente configurados

| Referência | Valor |
| --- | ---: |
| Limite inferior | 70 |
| Início da faixa ideal | 75 |
| Fim da faixa ideal | 85 |
| Limite superior | 90 |
| Faixa do eixo vertical | 30 a 130 |

O código rotula os valores de pico e vale com o símbolo `%`, mas os TXT armazenam somente um número, sem unidade física. Confirme a unidade e a interpretação da métrica antes de tratar os limites como micrômetros ou outro padrão metrológico. As faixas são parâmetros do script, não uma validação automática de conformidade.

## Dados e publicação — 13/12/2026

Os arquivos de entrada versionados são exemplos sintéticos. Imagens, PDFs e planilhas operacionais anteriores foram retirados da árvore atual. Faça uma cópia dos TXT antes de editar ou substituir a base; para dados reais autorizados, configure uma pasta local fora do Git. A remoção da versão atual **não remove cópias dos commits antigos**; a auditoria de histórico registra essa pendência separadamente.
