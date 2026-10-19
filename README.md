# Análise estatística - TI Verde

Processamento dos dados do questionário do TCC sobre práticas de TI Verde nas empresas. As respostas são de escala Likert de 5 pontos, coletadas com 34 respondentes. O valor numérico (1 a 5) é lido do início de cada resposta, no formato `N - texto da alternativa`.

As perguntas G1, G2 e G3 (estado, área de atuação e porte) são categóricas e ficam fora dos cálculos. A G4 entra na mediana e no desvio padrão, mas não no Alfa de Cronbach.

## Mediana e desvio padrão por pergunta

| Item | Pergunta | Mediana | Desvio padrão |
|---|---|---:|---:|
| G4 | Qual das seguintes opções melhor descreve seu nível de conhecimento com o tema TI Verde? | 3,0 | 1,041 |
| PC1 | Com que frequência a empresa realiza campanhas e treinamentos de conscientização sobre TI Verde para os colaboradores? | 1,5 | 1,099 |
| PC2 | O quão importante a empresa considera a sustentabilidade e as práticas de TI Verde? | 3,0 | 1,369 |
| PC3 | Qual o grau de importância atribuído pela organização referente à seleção de fornecedores detentores de certificações ambientais? | 3,0 | 1,379 |
| PC4 | O quão ativo é o envolvimento da área de TI em comitês ou grupos de trabalho relacionados à sustentabilidade? | 1,0 | 1,369 |
| DV1 | Em termos percentuais, qual a representatividade dos servidores virtualizados em relação à infraestrutura total da empresa? | 5,0 | 1,012 |
| DV2 | A empresa planeja realizar a migração de servidores para a nuvem? | 5,0 | 1,257 |
| DR1 | Com que frequência a empresa realiza a reciclagem de peças, cartuchos e equipamentos de TI? | 3,0 | 1,409 |
| DR2 | Com que frequência a empresa doa ou destina equipamentos de TI ainda funcionais para instituições, ONGs ou programas sociais? | 3,0 | 1,282 |
| DR3 | A empresa estabelece parcerias ou fornece incentivos para empresas recicladoras de equipamentos eletrônicos? | 2,0 | 1,351 |
| DR4 | Qual o nível de organização do processo de coleta e descarte dos equipamentos de TI obsoletos ou danificados? | 3,0 | 1,193 |
| DR5 | A empresa possui pontos de coleta específicos para o descarte de resíduos eletrônicos? | 2,0 | 1,399 |
| FE1 | Qual o percentual aproximado de energia renovável (solar, eólica, etc.) utilizado na empresa? | 1,0 | 1,314 |
| FE2 | A empresa tem planos para aumentar o uso de energias renováveis? | 2,0 | 1,155 |
| FE3 | A empresa possui ou está em processo de obtenção de certificações ambientais relacionadas ao uso de energia? | 2,0 | 1,381 |
| HW1 | Com que frequência a empresa realiza manutenção preventiva em equipamentos de TI para prolongar sua vida útil? | 4,0 | 1,133 |
| HW2 | Com que frequência a empresa escolhe fazer upgrade de equipamentos (aumento de memória, HD/SSD, etc.) ao invés de substituir completamente? | 4,0 | 1,098 |
| HW3 | Ao adquirir novos equipamentos de TI, qual o nível de prioridade que a empresa dá à eficiência energética (selo Energy Star, EPEAT, Procel, etc.)? | 3,0 | 1,208 |
| I1 | A empresa utiliza serviços terceirizados de impressões? | 3,0 | 1,679 |
| I2 | Quão restritivas são as políticas de impressão da empresa? | 2,0 | 1,244 |
| I3 | Qual o estágio de digitalização de processos e documentos na empresa? | 5,0 | 1,359 |
| GED1 | A empresa possui ou está em processo de implementação de um sistema de Gestão Eletrônica de Documentos (GED)? | 4,0 | 1,473 |
| GED2 | Qual o percentual de processos de aprovação e assinatura de documentos que acontecem de forma totalmente eletrônica? | 5,0 | 0,961 |

## Alfa de Cronbach por categoria

| Categoria | Itens | Alfa | IC 95% |
|---|---:|---:|---|
| Práticas de conscientização (PC) | 4 | 0,889 | [0,812; 0,939] |
| Datacenter Verde (DV) | 2 | 0,701 | [0,401; 0,851] |
| Descarte e Reciclagem (DR) | 5 | 0,902 | [0,838; 0,946] |
| Fontes alternativas de energia (FE) | 3 | 0,806 | [0,658; 0,897] |
| Hardware (HW) | 3 | 0,728 | [0,519; 0,855] |
| Impressão (I) | 3 | -0,238 | [-1,188; 0,340] |
| Gestão Eletrônica de Documentos (GED) | 2 | 0,515 | [0,029; 0,758] |

## Alfa de Cronbach geral

Calculado com os 22 itens das sete categorias, sem as perguntas do bloco Geral (G1 a G4).

| Itens | Respondentes | Alfa | IC 95% |
|---:|---:|---:|---|
| 22 | 34 | 0,904 | [0,850; 0,945] |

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

## Como executar

```bash
pip install -r requirements.txt
PYTHONPATH=src python main.py
```

O script imprime as tabelas no terminal e salva os gráficos em `resultados/`. Os dados ficam em `dados/tcc_dados_normalizados.csv`.
