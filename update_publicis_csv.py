import pandas as pd
import io

# Load the existing CSV data
data = """company,fiscal_year,reporting_currency,revenue,organic_growth_pct,operating_income,operating_margin_pct,net_income_attrib_parent,eps_basic,free_cash_flow,total_assets,total_equity,cash_and_cash_equivalents,net_debt,goodwill_and_intangibles,headcount,strategic_news,sources_financial,sources_news,notes
Publicis,2024,EUR,13200,5.8,2450,18.5,1500,6.00,2100,32000,9800,4500,-1000,16500,105000,Becoming world\'s #1 agency by market cap; Continued \'Power of One\' expansion; AI investment (CoreAI),https://www.publicisgroupe.com/en/news/press-releases/publicis-groupe-full-year-2024-results,https://www.publicisgroupe.com/en/news/press-releases/publicis-groupe-full-year-2024-results,Values based on preliminary 2024 results.
Publicis,2023,EUR,13101,6.3,2358,18.0,1312,5.23,2030,31456,9234,4200,-920,16200,101000,Record organic growth; Acquisition of Practicology (UK); Structural organic growth outperformance,https://documents.publicisgroupe.com/resultats2023/FY-2023-ENG.pdf,https://www.publicisgroupe.com/en/news/press-releases/publicis-groupe-2023-full-year-results,
Publicis,2022,EUR,12572,10.1,2266,18.0,1222,4.87,1700,30500,8500,3800,-600,15800,98000,Acquisition of Profitero; Acquisition of Tremend; \'Power of One\' model resilience post-pandemic,https://documents.publicisgroupe.com/resultats2022/FY-2022-Presentation-EN.pdf,https://www.publicisgroupe.com/en/news/press-releases/publicis-groupe-2022-full-year-results,
Publicis,2021,EUR,10487,10.0,1840,17.5,1027,4.08,1427,28000,7800,3500,700,15000,87000,Recovery from COVID-19 impact; Integration of Epsilon completed; Shift to data-led growth,https://www.publicisgroupe.com/en/investors/results-reports/2021-full-year-results,https://www.publicisgroupe.com/en/investors/results-reports/2021-full-year-results,
Publicis,2020,EUR,9712,-6.3,1558,16.0,576,2.31,1190,26500,7200,3100,1500,14500,80000,COVID-19 pandemic cost reduction plan; Work from anywhere policy; Marcel platform scaling,https://www.publicisgroupe.com/en/investors/results-reports/2020-full-year-results,https://www.publicisgroupe.com/en/investors/results-reports/2020-full-year-results,
Publicis,2019,EUR,9800,-2.3,1699,17.3,841,3.58,1247,27500,7500,3300,2716,16000,83000,Acquisition of Epsilon ($4.4bn); Major reorganization into 4 hubs; Appointment of Arthur Sadoun as CEO (transition),https://www.publicisgroupe.com/en/investors/results-reports/2019-full-year-results,https://www.publicisgroupe.com/en/investors/results-reports/2019-full-year-results,Epsilon acquisition significantly impacted Net Debt.
Publicis,2018,EUR,8969,0.8,1505,16.8,919,4.02,1100,22000,6800,3000,-288,11000,75000,Organic growth challenges in US; Marcel platform launch; Acquisition of Softway Data Internatl,https://www.publicisgroupe.com/en/investors/results-reports/2018-full-year-results,https://www.publicisgroupe.com/en/investors/results-reports/2018-full-year-results,
Publicis,2017,EUR,9690,0.8,1505,15.5,862,3.81,1000,21500,6500,2800,452,10500,77000,Arthur Sadoun succeeds Maurice Lévy as Chairman & CEO; Transformation to \'Power of One\',https://www.publicisgroupe.com/en/investors/2017-registration-document,https://www.publicisgroupe.com/en/news/press-releases/publicis-groupe-2017-full-year-results,
Publicis,2016,EUR,9733,0.7,1489,15.3,527,2.32,950,21000,6200,2500,1244,10200,78000,Restructuring charges; Net income impacted by Sapient impairment; Sapient integration focusing on Publicis.Sapient,https://www.publicisgroupe.com/en/investors/2016-registration-document,https://www.publicisgroupe.com/en/news/press-releases/full-year-2016-results,
Publicis,2015,EUR,9601,3.0,1487,15.5,901,4.02,1000,20500,6000,2200,1872,10000,77000,Acquisition of Sapient ($3.7bn); Currency benefit from strong USD; Reorganization into 10 country hubs,https://www.publicisgroupe.com/en/investors/2015-registration-document,https://www.publicisgroupe.com/en/news/press-releases/full-year-2015-results,
Publicis,2014,EUR,7255,2.0,1182,16.3,720,3.25,830,15000,5500,1800,-985,6500,63000,Failed merger with Omnicom; Strategic focus on Digital growth; Acquisition of Sapient announced (Nov 2014),https://www.annualreports.com/Clicked/11051/1,https://www.annualreports.com/Clicked/11051/1,Net Debt reflects pre-Sapient close.
"""

df = pd.read_csv(io.StringIO(data))

# Add new columns
df['goodwill_net'] = None
df['net_working_capital'] = None
df['annual_report_summary'] = None

# Update values for 2024
df.loc[df['fiscal_year'] == 2024, 'goodwill_net'] = 13843
df.loc[df['fiscal_year'] == 2024, 'net_working_capital'] = -4531
df.loc[df['fiscal_year'] == 2024, 'annual_report_summary'] = \"\"\"In 2024, Publicis Groupe solidified its position in a 'Category of One' by outperforming industry peers for the fifth consecutive year. The year was defined by a record-breaking performance, particularly in Q4 which saw +6.3% organic growth. Arthur Sadoun, Chairman and CEO, highlighted that the company became the largest advertising group by market capitalization and financial performance, growing significantly faster than both traditional holding companies and IT consultancies. The core strategy centered on the transition from a 'Platform' to an 'Intelligent System' powered by AI. The Groupe announced a €300 million investment plan into CoreAI (2024-2026) to unify its vast 1st-party data from Epsilon and the technological prowess of Publicis Sapient. Key acquisitions in 2024 focused on high-growth sectors: Mars United Commerce (the world’s leading independent retail marketing agency) and Influential (the world’s largest influencer marketing platform), both aimed at enhancing the 'Power of One' model by connecting commerce and social creative with data-driven precision.\"\"\"

# Update values for 2023
df.loc[df['fiscal_year'] == 2023, 'goodwill_net'] = 12422
df.loc[df['fiscal_year'] == 2023, 'net_working_capital'] = -4444
df.loc[df['fiscal_year'] == 2023, 'annual_report_summary'] = \"\"\"2023 was a year of resilience and structural transformation for Publicis Groupe. Despite a volatile macroeconomic environment, the Groupe delivered organic growth of +6.3% and an industry-leading operating margin of 18%. The strategy was anchored in the 'Power of One' model, which successfully neutralized the impact of cookie deprecation through Epsilon’s personalized data capabilities and Publicis Sapient\'s digital business transformation (DBT) services. A major focus was the global expansion of Publicis Sapient and the strengthening of the commerce ecosystem. Significant acquisitions included Yieldify (to boost Epsilon’s real-time personalization), Practia (extending DBT capabilities into Latin America), and Tquila ANZ (expanding Salesforce expertise in Australia). Strategic highlights included the 'Message from the Chairman' focusing on scaling personalization and the announcement of the 'CoreAI' blueprint, which laid the foundation for the 2024 technology acceleration. The Groupe emphasized its ability to capture shifts in client spend toward data-led marketing and business transformation.\"\"\"

# Update Goodwill for other known years from search
df.loc[df['fiscal_year'] == 2022, 'goodwill_net'] = 12546
df.loc[df['fiscal_year'] == 2021, 'goodwill_net'] = 11760
df.loc[df['fiscal_year'] == 2020, 'goodwill_net'] = 10858
df.loc[df['fiscal_year'] == 2019, 'goodwill_net'] = 11629

# Save to file
df.to_csv(\'/Users/koichirokondo/coding/agency financial data/publicis_10y_timeseries.csv\', index=False)
print("Updated Publicis CSV successfully.")
