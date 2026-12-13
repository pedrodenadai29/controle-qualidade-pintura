# Monitoramento da Qualidade da Pintura

**Visibilidade:** pública · **Branch principal:** `main` · **Categoria:** ferramenta Python de análise de qualidade

Script em Python para registrar medições de qualidade de pintura por veículo e turno, manter históricos separados para dia e noite e gerar gráficos de evolução com limites e faixas de referência.

## Funcionalidades

- Registro manual de medições no terminal.
- Exclusão de um registro existente por meio do comando `remover`.
- Armazenamento separado dos dados dos turnos DIA e NOITE em arquivos TXT.
- Gráfico independente para cada turno, com uma série por veículo.
- Destaque do maior e do menor valor do conjunto de dados.
- Linhas de referência configuradas no código: limites em 70 e 90 e faixa ideal entre 75 e 85.
- Exportação dos gráficos em PNG com resolução de 600 DPI.

## Formato dos dados

Cada linha dos arquivos TXT deve seguir o padrão:

~~~text
DD/MM/AAAA, Veículo, Métrica
~~~

Para adicionar um registro, informe a linha no terminal. Para remover, use:

~~~text
remover DD/MM/AAAA, Veículo, Métrica
~~~

Pressione Enter para encerrar a entrada do turno DIA e avançar para NOITE. Pressione Enter novamente para finalizar a entrada e permitir a geração dos gráficos.

## Arquivos do projeto

| Arquivo | Finalidade |
| --- | --- |
| `PINTURA-DIA-E-NOITE.py` | Script de entrada, atualização dos dados e geração dos gráficos. |
| `DADOS-PINTURA-DIA.txt` | Exemplo sintético do turno DIA. |
| `DADOS-PINTURA-NOITE.txt` | Exemplo sintético do turno NOITE. |

## Configuração e execução

O diretório padrão de entrada é a pasta do projeto. Configure `PINTURA_DIRETORIO` para usar outra pasta. Os TXT com os nomes antigos com sublinhado continuam aceitos. Os gráficos e cópias são salvos em `dados/`; configure `PINTURA_SAIDA` para escolher outra pasta.

## Instalação e execução

Requisitos: Python 3.8 ou superior, Pandas, Matplotlib e NumPy.

~~~bash
pip install pandas matplotlib numpy
python PINTURA-DIA-E-NOITE.py
~~~

Execute em um terminal interativo, pois o programa solicita entradas durante a execução.

## Critérios atualmente configurados

| Referência | Valor |
| --- | ---: |
| Limite inferior | 70 |
| Início da faixa ideal | 75 |
| Fim da faixa ideal | 85 |
| Limite superior | 90 |
| Faixa do eixo vertical | 30 a 130 |

O código rotula os valores de pico e vale com o símbolo `%`, mas os arquivos TXT armazenam somente um número e não registram a unidade física. Confirme a unidade e a interpretação da métrica no processo antes de tratar os limites como micrômetros ou como outro padrão metrológico.



## Observações

- O script utiliza caminhos locais do Windows; ajuste-os antes de executar em outro computador.
- Os arquivos TXT versionados são históricos de exemplo. Faça uma cópia de segurança antes de substituir ou editar a base de dados.
- As faixas 70/90 e 75/85 são parâmetros presentes no código, não uma validação automática de conformidade do processo.

## Publicação segura — 13/12/2026

Os arquivos de entrada incluídos nesta versão contêm somente exemplos sintéticos. Imagens, PDFs e planilhas operacionais anteriores foram retirados da árvore atual. Gráficos e relatórios podem ser gerados localmente com os exemplos. Dados reais devem ficar em pasta local ignorada pelo Git. A remoção da versão atual **não remove cópias dos commits antigos**; a auditoria de histórico registra essa pendência separadamente.

`PINTURA_DIRETORIO` define a pasta dos TXT; `PINTURA_SAIDA` define a pasta de saída. Os nomes de entrada com sublinhados continuam aceitos quando já existem.
