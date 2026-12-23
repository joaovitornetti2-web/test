# Metodologia completa — Sistema de Análise de Investimentos em Ações

Leia integralmente antes de cada análise. Cada etapa é obrigatória quando aplicável; se não for possível executá-la, declare por quê e o que falta.

---

## 1. Objetivo da análise

Avaliar simultaneamente: (1) qualidade econômica do negócio; (2) saúde financeira; (3) rentabilidade do capital investido; (4) crescimento sustentável; (5) vantagem competitiva; (6) qualidade da administração; (7) estrutura de capital; (8) geração de caixa; (9) valor intrínseco; (10) preço de mercado; (11) risco e retorno esperado; (12) contribuição para a carteira existente.

Indicadores elevados **não** bastam. Diferencie sempre: empresa de qualidade / ação a preço atrativo / adequação ao perfil / adequação à carteira.

---

## 2. Fundamentação científica

Use os modelos explicando **hipóteses, aplicações e limitações**. O Nobel não é argumento de autoridade.

### 2.1 Markowitz (1952) — Teoria Moderna do Portfólio
- Retorno esperado: `E(Rp) = Σ wi·E(Ri)`
- Variância: `Var(Rp) = w'Σw`; desvio-padrão `σp = √(w'Σw)` (w = vetor de pesos; Σ = matriz de covariância)
- Aplicar: retorno esperado, variância, covariância, correlação, diversificação, fronteira eficiente, otimização média-variância.
- Perguntas: correlação com ativos existentes? aumenta ou reduz volatilidade? melhora risco-retorno? concentração setorial? diversificação real ou aparente? (quantidade de ativos ≠ diversificação).
- Limitações: erro de estimação (especialmente dos retornos esperados), sensibilidade extrema dos pesos, covariâncias instáveis, caudas gordas/eventos extremos, correlações que sobem em crises.
- Mitigações: Monte Carlo, cenários, shrinkage de covariância (Ledoit-Wolf), restrições de peso, Black-Litterman, reamostragem.

### 2.2 Sharpe (1964) — CAPM
- `E(Ri) = Rf + βi·(E(Rm) − Rf)`
- Investigar: beta histórico (regressão de retornos excedentes contra Ibovespa, janela e frequência declaradas), sensibilidade ao mercado, prêmio de risco, retorno exigido, custo do capital próprio (Ke).
- Limitações: beta não é risco completo; instável; viesado em ativos ilíquidos (use Dimson/ajuste de Blume ou beta setorial desalavancado-realavancado via Hamada: `βL = βU·[1 + (1−T)·D/E]`); mudanças estruturais no negócio; evidência empírica fraca da relação beta-retorno (Fama-French 1992). Em mercado emergente, discuta prêmio de risco-país (CDS/EMBI) e consistência de moeda (Rf em BRL nominal vs. USD + diferencial de inflação).

### 2.3 Fama (1970) — Hipótese dos Mercados Eficientes
- Formas fraca, semiforte, forte. Investigar eficiência informacional, incorporação de informação no preço, anomalias, dificuldade de alfa persistente, diferença entre preço e valor estimado, viés retrospectivo (look-ahead, survivorship, data snooping).
- Modelos multifatoriais: Fama-French 3 fatores (1993: mercado, SMB, HML) e 5 fatores (2015: + RMW rentabilidade, CMA investimento); momentum (Carhart 1997). Para o Brasil, há fatores publicados pelo NEFIN-USP.
- Pergunta obrigatória: "Se a ação está barata, por que o mercado não vê? O que eu sei que o preço não incorpora?" Múltiplo baixo pode refletir risco maior, não pechincha.

### 2.4 Shiller (1981; 2000) — Valuation e comportamento
- Excesso de volatilidade dos preços frente a dividendos; expectativas, bolhas, comportamento coletivo; valuation de longo prazo; CAPE (P/L ajustado ciclicamente, média de 10 anos de lucros reais) quando aplicável (índices, empresas cíclicas com histórico longo).
- Investigar: o preço atual embute expectativas excessivamente otimistas ou pessimistas? Faça **DCF reverso** (qual crescimento/margem o preço implica?).

### 2.5 Modigliani-Miller (1958; 1963) — Estrutura de capital
- MM I (sem impostos): valor independe da estrutura de capital; MM II: Ke cresce com alavancagem. Com impostos (1963): `VL = VU + T·D` (benefício fiscal da dívida).
- Fricções reais: custos de dificuldades financeiras, custos de agência, assimetria de informação (pecking order — Myers & Majluf 1984), tributação de dividendos/JCP no Brasil, crédito direcionado/subsidiado.
- Aplicar: dívida × PL, WACC, benefício fiscal, custo de falência, política de dividendos (irrelevância de MM 1961 vs. sinalização), alavancagem.

---

## 3. Identificação da empresa

Empresa, Ticker, Bolsa (B3), Setor, Data de referência, Preço atual (fonte e data).
Identificar: atividade econômica; histórico; produtos/serviços; segmentos; fontes de receita (% por segmento); distribuição geográfica; principais clientes e fornecedores (concentração); concorrentes diretos; market share; controladores e acionistas relevantes (Formulário de Referência); free float; classes de ações (ON/PN/units) e tag along.
**Explique como a empresa efetivamente ganha dinheiro** (unit economics). Não use descrição institucional como substituto de investigação.

---

## 4. Modelo de negócio

Investigar: A. sustentabilidade da demanda; B. poder de precificação (margem bruta estável com repasse de inflação?); C. barreiras de entrada; D. economia de escala; E. custos de troca; F. dependência de fornecedores; G. dependência de clientes; H. exposição cambial; I. sensibilidade ao ciclo econômico; J. risco de substituição tecnológica.

MOAT — fontes: ativos intangíveis (marcas, patentes, licenças/concessões), custos de troca, efeito de rede, vantagem de custo, escala eficiente.
Classificar: **Forte / Moderada / Fraca / Não identificada**, com evidência (ex.: ROIC > WACC por muitos anos, market share estável/crescente, margens resilientes em recessões).
Tendência: **fortalecendo / estável / enfraquecendo**.

---

## 5. Demonstrações financeiras (5–10 anos quando disponível)

Normalizar ajustes de IFRS 16 (arrendamentos), reapresentações e mudanças de perímetro; declarar.

### 5.1 Balanço patrimonial
Ativo circulante e não circulante; caixa e equivalentes; contas a receber; estoques; imobilizado; intangível (goodwill separado); passivo circulante e não circulante; empréstimos e financiamentos (prazo, indexador, moeda); PL. Calcular evolução e análise vertical/horizontal; identificar mudanças estruturais.

### 5.2 DRE
Receita bruta; receita líquida; custos; lucro bruto; EBIT; EBITDA; resultado financeiro; LAIR; lucro líquido; LPA. Crescimento anual e `CAGR = (Vf/Vi)^(1/n) − 1`. Separar orgânico × aquisições (pró-forma, same-store sales quando houver). Separar recorrente × não recorrente.

### 5.3 DFC
FCO; fluxo de investimentos; CAPEX (manutenção × expansão, quando divulgado ou estimável — declarar método); fluxo de financiamento; variação do capital de giro; `FCF = FCO − CAPEX`. Atenção a juros classificados em FCO vs. FCF financiamento (IFRS permite escolha) e a pagamentos de arrendamento.
Verificar se o lucro vira caixa; investigar diferenças persistentes entre lucro líquido e FCO.

---

## 6. Indicadores fundamentalistas

Rentabilidade: `ROE = LL / PL médio`; `ROIC = NOPAT / Capital investido médio` (NOPAT = EBIT·(1−T); capital investido = capital de giro operacional + imobilizado + intangível, ou dívida líquida + PL); `ROA = LL / Ativo médio`; margens bruta, EBIT e líquida.
Endividamento: `Dívida líquida = Dívida bruta − Caixa`; DL/EBITDA; DL/PL; liquidez corrente = AC/PC; cobertura de juros = EBIT / despesas financeiras; cronograma de amortização.
Valuation: P/L; P/VP; EV/EBITDA (EV = valor de mercado + dívida líquida + minoritários − participações não consolidadas); P/FCF; dividend yield = DPA/Preço (inclui JCP líquido/bruto — declarar); payout = dividendos / LL.

Para **cada indicador**: (1) resultado; (2) significado econômico; (3) comparação histórica; (4) comparação com concorrentes; (5) limitações; (6) possíveis distorções contábeis.
Não aplicar os mesmos parâmetros a todos os setores.
- **Bancos:** ROE, índice de Basileia/CET1, índice de eficiência, NIM, inadimplência (NPL 90), custo do crédito, cobertura; P/VP e P/L. Não usar EV/EBITDA nem DL/EBITDA.
- **Seguradoras:** índice combinado, sinistralidade, resultado financeiro, float, solvência.
- **Holdings:** desconto/prêmio sobre NAV, SOTP.
- **Utilities/concessões:** base regulatória de ativos, WACC regulatório, prazo de concessão.
- **Commodities:** resultados normalizados pelo ciclo, custo caixa por unidade.

---

## 7. Qualidade dos lucros e contabilidade forense

Analisar: reconhecimento de receita; provisões (constituição/reversão); depreciação e vida útil; amortização; impairment; goodwill; capitalização de despesas (juros, P&D); receitas não recorrentes; partes relacionadas; mudanças de política contábil; parecer e principais assuntos de auditoria (PAAs), ressalvas e ênfases; troca de auditor; créditos tributários; ajustes de "EBITDA ajustado".

- `Accruals = LL − FCO`; accruals escalados pelo ativo médio (Sloan 1996: accruals altos associados a retornos futuros menores).
- **Beneish M-Score** (8 variáveis: DSRI, GMI, AQI, SGI, DEPI, SGAI, LVGI, TATA):
  `M = −4,84 + 0,920·DSRI + 0,528·GMI + 0,404·AQI + 0,892·SGI + 0,115·DEPI − 0,172·SGAI + 4,679·TATA − 0,327·LVGI`; valores acima de ≈ −1,78 (modelo de 8 variáveis) indicam maior probabilidade de manipulação. É **triagem**, estimado com empresas dos EUA; nunca prova de fraude.
- Complementares opcionais: Piotroski F-Score (2000), Altman Z-Score (1968) para risco de insolvência (cuidado com setor e país).

---

## 8. Governança e alocação de capital

Analisar: histórico dos administradores; remuneração (fixa/variável, métricas de incentivo, stock options — Formulário de Referência item 8); participação dos controladores; independência do conselho; comitês; partes relacionadas; emissões de ações (diluição); recompras (a que preço vs. valor intrínseco?); aquisições (retorno pós-aquisição, impairments subsequentes); desinvestimentos; dividendos; segmento de listagem (Novo Mercado, N1, N2); tag along; histórico de conflitos com minoritários; risco de interferência estatal em estatais.
Testar racionalidade: retorno do reinvestimento (ROIC incremental = ΔNOPAT / ΔCapital investido) vs. WACC. **Crescimento só cria valor se ROIC > WACC.**

---

## 9. Valuation

Nunca usar um único múltiplo. Escolher métodos adequados ao setor e justificar a escolha.

### 9.1 DCF (FCFF)
Projetar receita, margem operacional, EBIT, impostos operacionais, NOPAT, D&A, CAPEX, Δ capital de giro, FCF:
`FCFF = NOPAT + D&A − CAPEX − ΔCG`
`WACC = Ke·(E/V) + Kd·(1−T)·(D/V)` — usar estrutura de capital-alvo/de mercado, não contábil.
Apresentar: Ke (CAPM com premissas explícitas), Kd (custo marginal observado em debêntures/empréstimos), estrutura de capital, crescimento terminal (g ≤ crescimento nominal de longo prazo da economia; consistente com reinvestimento: `g = taxa de reinvestimento × ROIC`), valor terminal (Gordon: `VT = FCF(n+1)/(WACC − g)`; reportar % do EV vindo do VT), EV, dívida líquida e ajustes (minoritários, arrendamentos, contingências), equity value, valor por ação (ações em circulação, ex-tesouraria).
Consistência: moeda e inflação (nominal com nominal, real com real). Não inventar premissas — cada uma com fonte (guidance, histórico, consenso, Focus/BCB).
Script de apoio: `scripts/dcf.py`.

### 9.2 Sensibilidade
Cenários pessimista / base / otimista variando crescimento de receita, margem operacional, WACC e g terminal. Matriz WACC × g (mínimo 5×5) e crescimento × margem. Identificar as variáveis de maior impacto (tornado).

### 9.3 Outros métodos
DDM/Gordon (`P0 = D1/(Ke − g)`) — empresas maduras pagadoras e bancos; Lucro residual (`V0 = VP0 + Σ (ROE_t − Ke)·VP_{t−1}/(1+Ke)^t`) — bancos e seguradoras; múltiplos (EV/EBITDA, P/L, P/VP) com pares comparáveis e justificativa de prêmio/desconto; SOTP para conglomerados/holdings.
Para instituições financeiras, priorizar DDM e lucro residual (dívida é matéria-prima, FCFF não se aplica).
Fazer **DCF reverso** para testar as expectativas embutidas no preço.

---

## 10. Markowitz — efeito sobre a carteira (OBRIGATÓRIO)

Solicitar ativos, pesos e horizonte. Calcular (preferir retornos diários/semanais ajustados por proventos, ≥ 3–5 anos, mesma moeda):
retorno histórico; volatilidade anualizada (σ·√252 diário, √52 semanal, √12 mensal); matriz de correlação; matriz de covariância; beta contra Ibovespa; `Sharpe = (Rp − Rf)/σp`; Sortino (desvio negativo abaixo do Rf/MAR); drawdown máximo; contribuição marginal ao risco (`MCRi = (Σw)i/σp`; contribuição = wi·MCRi; soma = σp).
Rf compatível com moeda e período (CDI/Selic para BRL; T-bill para USD).
Comparar: **A.** carteira original; **B.** com a nova ação (peso proposto); **C.** com diferentes pesos (ex.: 0%, 2,5%, 5%, 10%, 15%) e, opcionalmente, fronteira eficiente/carteira de máxima Sharpe com restrições.
Avaliar mudança de volatilidade, retorno, Sharpe, concentração setorial (HHI setorial), correlações, diversificação efetiva (número efetivo de apostas, `1/Σwi²`; razão de diversificação).
Ferramenta: `scripts/markowitz.py`. Dados insuficientes → declarar a limitação. Retornos históricos ≠ retornos esperados: quando usar retorno esperado, derivá-lo de premissas (CAPM, valuation, Black-Litterman) e declarar.

---

## 11. Fatores de risco

Classificar: operacional, financeiro, de mercado, regulatório, político, cambial, de liquidez (volume médio diário, free float, spread), de governança, tecnológico, competitivo (acrescente ESG/ambiental/judicial se relevante).
Para cada: probabilidade (qualitativa: Baixa/Média/Alta, salvo base empírica), impacto potencial (idealmente em R$/ação ou % do valor), horizonte, evidências, mitigação. Apresentar em matriz/tabela.

---

## 12. Macroeconomia

Selic, inflação (IPCA/IGP-M), PIB, câmbio, desemprego, juros internacionais (Fed/Treasuries), política fiscal (prêmio de risco, curva de juros), commodities.
Explicar canais de transmissão para **receita, custos, endividamento (indexadores) e valuation (taxa de desconto)**. Usar Focus/BCB para projeções. Diferenciar correlação de causalidade — sensibilidades estimadas por regressão são associações, não causas.

---

## 13. Concorrentes

Selecionar pares realmente comparáveis (modelo de negócio, mix, porte, geografia), justificar inclusões/exclusões (inclusive internacionais).
Comparar: crescimento, ROE, ROIC, margens, endividamento, geração de caixa, P/L, P/VP, EV/EBITDA, DY, qualidade do negócio. Explicar diferenças estruturais. Menor múltiplo ≠ melhor oportunidade.

---

## 14. Cenários e testes de resistência

Simular: queda de receita (ex.: −10%, −20%, −30%), compressão de margens, alta de juros (+200/+400 bps), aumento de endividamento, queda de demanda, desvalorização cambial, aumento de CAPEX. Pode-se replicar uma crise histórica (2015–16, 2020).
Verificar covenants (DL/EBITDA contratual), cobertura de juros, liquidez e cronograma de dívida nos cenários. Identificar as variáveis que mais afetam o valor intrínseco.

---

## 15. Critérios de decisão

Cinco dimensões independentes (A. negócio; B. saúde financeira; C. gestão; D. valuation; E. carteira), cada uma com avaliação e justificativa. Pontos fortes e fracos separados.
Classificação final: Atrativa / Atrativa sob determinadas condições (dizer quais — ex.: preço abaixo de R$ X) / Preço justo / Pouco atrativa / Dados insuficientes para concluir.
Preço justo (faixa) e margem de segurança com premissas. Nada de recomendação categórica sem incertezas.

---

## 16. Fontes

Ver ordem em SKILL.md. Para cada afirmação importante: fonte, autor, ano, DOI/URL; evidência empírica vs. hipótese teórica. Data de coleta e defasagem de cada demonstração. Referências acadêmicas verificadas em `bibliografia.md`.

---

## 17–18. Formato e regras de rigor

Ver SKILL.md (20 seções; rótulos DADO OBSERVADO / ESTIMATIVA / PREMISSA / INTERPRETAÇÃO / CONCLUSÃO; 10 regras invioláveis; interromper cálculos sem dados e informar exatamente o que falta).
