# Análise estatística - TI Verde

Processamento dos dados do questionário do TCC sobre práticas de TI Verde nas empresas. As respostas são de escala Likert de 5 pontos, coletadas com 37 respondentes. O valor numérico (1 a 5) é lido do início de cada resposta, no formato `N - texto da alternativa`.

As perguntas G1, G2 e G3 (estado, área de atuação e porte) são categóricas e ficam fora dos cálculos. A G4 entra na mediana e no desvio padrão, mas não no Alfa de Cronbach.

## Mediana e desvio padrão por pergunta

| Item | Pergunta | Mediana | Desvio padrão |
|---|---|---:|---:|
| G4 | Qual das seguintes opções melhor descreve seu nível de conhecimento com o tema TI Verde? | 3,0 | 1,107 |
| PC1 | Com que frequência a empresa realiza campanhas e treinamentos de conscientização sobre TI Verde para os colaboradores? | 2,0 | 1,187 |
| PC2 | O quão importante a empresa considera a sustentabilidade e as práticas de TI Verde? | 3,0 | 1,391 |
| PC3 | Qual o grau de importância atribuído pela organização referente à seleção de fornecedores detentores de certificações ambientais? | 3,0 | 1,384 |
| PC4 | O quão ativo é o envolvimento da área de TI em comitês ou grupos de trabalho relacionados à sustentabilidade? | 1,0 | 1,436 |
| DV1 | Em termos percentuais, qual a representatividade dos servidores virtualizados em relação à infraestrutura total da empresa? | 5,0 | 0,982 |
| DV2 | A empresa planeja realizar a migração de servidores para a nuvem? | 5,0 | 1,330 |
| DR1 | Com que frequência a empresa realiza a reciclagem de peças, cartuchos e equipamentos de TI? | 3,0 | 1,397 |
| DR2 | Com que frequência a empresa doa ou destina equipamentos de TI ainda funcionais para instituições, ONGs ou programas sociais? | 3,0 | 1,288 |
| DR3 | A empresa estabelece parcerias ou fornece incentivos para empresas recicladoras de equipamentos eletrônicos? | 2,0 | 1,336 |
| DR4 | Qual o nível de organização do processo de coleta e descarte dos equipamentos de TI obsoletos ou danificados? | 3,0 | 1,211 |
| DR5 | A empresa possui pontos de coleta específicos para o descarte de resíduos eletrônicos? | 2,0 | 1,443 |
| FE1 | Qual o percentual aproximado de energia renovável (solar, eólica, etc.) utilizado na empresa? | 2,0 | 1,320 |
| FE2 | A empresa tem planos para aumentar o uso de energias renováveis? | 2,0 | 1,145 |
| FE3 | A empresa possui ou está em processo de obtenção de certificações ambientais relacionadas ao uso de energia? | 2,0 | 1,431 |
| HW1 | Com que frequência a empresa realiza manutenção preventiva em equipamentos de TI para prolongar sua vida útil? | 4,0 | 1,136 |
| HW2 | Com que frequência a empresa escolhe fazer upgrade de equipamentos (aumento de memória, HD/SSD, etc.) ao invés de substituir completamente? | 4,0 | 1,089 |
| HW3 | Ao adquirir novos equipamentos de TI, qual o nível de prioridade que a empresa dá à eficiência energética (selo Energy Star, EPEAT, Procel, etc.)? | 3,0 | 1,214 |
| I1 | A empresa utiliza serviços terceirizados de impressões? | 3,0 | 1,676 |
| I2 | Quão restritivas são as políticas de impressão da empresa? | 2,0 | 1,203 |
| I3 | Qual o estágio de digitalização de processos e documentos na empresa? | 5,0 | 1,320 |
| GED1 | A empresa possui ou está em processo de implementação de um sistema de Gestão Eletrônica de Documentos (GED)? | 4,0 | 1,437 |
| GED2 | Qual o percentual de processos de aprovação e assinatura de documentos que acontecem de forma totalmente eletrônica? | 5,0 | 0,929 |

## Alfa de Cronbach por categoria

| Categoria | Itens | Alfa | IC 95% |
|---|---:|---:|---|
| Práticas de conscientização (PC) | 4 | 0,904 | [0,842; 0,946] |
| Datacenter Verde (DV) | 2 | 0,680 | [0,379; 0,835] |
| Descarte e Reciclagem (DR) | 5 | 0,909 | [0,853; 0,948] |
| Fontes alternativas de energia (FE) | 3 | 0,816 | [0,683; 0,899] |
| Hardware (HW) | 3 | 0,697 | [0,477; 0,834] |
| Impressão (I) | 3 | -0,310 | [-1,260; 0,282] |
| Gestão Eletrônica de Documentos (GED) | 2 | 0,527 | [0,081; 0,756] |

## Alfa de Cronbach geral

Calculado com os 22 itens das sete categorias, sem as perguntas do bloco Geral (G1 a G4).

| Itens | Respondentes | Alfa | IC 95% |
|---:|---:|---:|---|
| 22 | 37 | 0,905 | [0,854; 0,944] |

## Gráficos por pergunta

Distribuição das respostas de cada pergunta. Os arquivos ficam em `resultados/`, um por pergunta.

### Geral

![G1](resultados/G1.png)

![G2](resultados/G2.png)

![G3](resultados/G3.png)

![G4](resultados/G4.png)

### Práticas de conscientização

![PC1](resultados/PC1.png)

![PC2](resultados/PC2.png)

![PC3](resultados/PC3.png)

![PC4](resultados/PC4.png)

### Datacenter Verde

![DV1](resultados/DV1.png)

![DV2](resultados/DV2.png)

### Descarte e Reciclagem

![DR1](resultados/DR1.png)

![DR2](resultados/DR2.png)

![DR3](resultados/DR3.png)

![DR4](resultados/DR4.png)

![DR5](resultados/DR5.png)

### Fontes alternativas de energia

![FE1](resultados/FE1.png)

![FE2](resultados/FE2.png)

![FE3](resultados/FE3.png)

### Hardware

![HW1](resultados/HW1.png)

![HW2](resultados/HW2.png)

![HW3](resultados/HW3.png)

### Impressão

![I1](resultados/I1.png)

![I2](resultados/I2.png)

![I3](resultados/I3.png)

### Gestão Eletrônica de Documentos

![GED1](resultados/GED1.png)

![GED2](resultados/GED2.png)

## Respostas por porte da empresa

Barras empilhadas em 100%, com as respostas separadas por porte (Micro, Pequeno, Médio e Grande). Abaixo de cada barra está o número de respondentes do porte. As perguntas do bloco Geral ficam de fora. Os arquivos ficam em `resultados/porte/`.

### Práticas de conscientização

![PC1](resultados/porte/PC1.png)

![PC2](resultados/porte/PC2.png)

![PC3](resultados/porte/PC3.png)

![PC4](resultados/porte/PC4.png)

### Datacenter Verde

![DV1](resultados/porte/DV1.png)

![DV2](resultados/porte/DV2.png)

### Descarte e Reciclagem

![DR1](resultados/porte/DR1.png)

![DR2](resultados/porte/DR2.png)

![DR3](resultados/porte/DR3.png)

![DR4](resultados/porte/DR4.png)

![DR5](resultados/porte/DR5.png)

### Fontes alternativas de energia

![FE1](resultados/porte/FE1.png)

![FE2](resultados/porte/FE2.png)

![FE3](resultados/porte/FE3.png)

### Hardware

![HW1](resultados/porte/HW1.png)

![HW2](resultados/porte/HW2.png)

![HW3](resultados/porte/HW3.png)

### Impressão

![I1](resultados/porte/I1.png)

![I2](resultados/porte/I2.png)

![I3](resultados/porte/I3.png)

### Gestão Eletrônica de Documentos

![GED1](resultados/porte/GED1.png)

![GED2](resultados/porte/GED2.png)

## Como executar

```bash
pip install -r requirements.txt
PYTHONPATH=src python main.py
```

O script imprime as tabelas no terminal e salva os gráficos em `resultados/`. Os dados ficam em `dados/tcc_dados_normalizados.csv`.
