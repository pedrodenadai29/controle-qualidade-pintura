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
| `DADOS-PINTURA-DIA.txt` | Histórico de exemplo do turno DIA. |
| `DADOS-PINTURA-NOITE.txt` | Histórico de exemplo do turno NOITE. |
| `PINTURA-DIA-31-03-2025.png` e `PINTURA-NOITE-31-03-2025.png` | Exemplos de gráficos. |
| `previa-dados.png`, `previa-graficos.png`, `previa-script.png` | Imagens de referência. |

## Configuração necessária antes de executar

O script possui um diretório de dados fixado no início do arquivo:

~~~python
diretorio = r'C:\Users\pcicilini.CORP\PROGRAMAS EM PYTHON\PINTURA'
~~~

Altere esse caminho para a pasta que contém os arquivos de dados no seu computador.

O código procura os nomes `DADOS_PINTURA_DIA.txt` e `DADOS_PINTURA_NOITE.txt` (com sublinhado). Os arquivos de exemplo deste repositório usam hífens (`DADOS-PINTURA-DIA.txt` e `DADOS-PINTURA-NOITE.txt`). Copie/renomeie os exemplos para os nomes esperados ou ajuste as variáveis `arquivo_nome_dia` e `arquivo_nome_noite` no script.

Os arquivos atualizados também são copiados para a Área de Trabalho do usuário. Os gráficos são salvos ali com os nomes `PINTURA_DIA_DD-MM-YYYY.png` e `PINTURA_NOITE_DD-MM-YYYY.png`.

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

![Dados de exemplo](previa-dados.png)

![Gráficos de dia e noite](previa-graficos.png)

## Observações

- O script utiliza caminhos locais do Windows; ajuste-os antes de executar em outro computador.
- Os arquivos TXT versionados são históricos de exemplo. Faça uma cópia de segurança antes de substituir ou editar a base de dados.
- As faixas 70/90 e 75/85 são parâmetros presentes no código, não uma validação automática de conformidade do processo.