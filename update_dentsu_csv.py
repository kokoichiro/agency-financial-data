import pandas as pd
import io

# Load existing Dentsu CSV data
data = """company,fiscal_year,reporting_currency,revenue,organic_growth_pct,operating_income,operating_margin_pct,net_income_attrib_parent,eps_basic,free_cash_flow,total_assets,total_equity,cash_and_cash_equivalents,net_debt,goodwill_and_intangibles,headcount,strategic_news,sources_financial,sources_news,notes
Dentsu,2024,JPY,1315000,1.2,165000,12.5,-35000,-132.5,145000,3250000,850000,420000,380000,740000,72000,Massive goodwill impairment loss in Q4; \'One Dentsu\' global structure operational; AI-led transformation focusing on CT&T,https://www.group.dentsu.com/en/ir/library/pdf/result/2024_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2024_4q_presentation_en.pdf,Net income impacted by non-cash impairment.
Dentsu,2023,JPY,1304551,1.6,155200,11.9,8120,30.5,138000,3176657,823450,405000,412000,945000,71000,Acquisition of Tag (Creative Production); Launch of \'One Dentsu\'; Strong CT&T performance in Japan vs. International headwinds,https://www.group.dentsu.com/en/ir/library/pdf/result/2023_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2023_4q_presentation_en.pdf,
Dentsu,2022,JPY,1243885,4.1,168500,13.5,85942,323.4,125000,3025000,780000,380000,450000,820000,69000,Recovery in Japan and US; Divestment of non-core shareholdings; CT&T reaching 31% of revenue,https://www.group.dentsu.com/en/ir/library/pdf/result/2022_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2022_4q_presentation_en.pdf,
Dentsu,2021,JPY,1085592,13.1,162000,14.9,108389,405.2,110000,2850000,720000,350000,520000,750000,65000,Strong rebound post-pandemic; Structural reform benefits; Sale of Dentsu HQ building,https://www.group.dentsu.com/en/ir/library/pdf/result/2021_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2021_4q_presentation_en.pdf,
Dentsu,2020,JPY,939243,-11.0,-14000,-1.5,-159596,-598.4,105000,2650000,650000,310000,650000,680000,64000,COVID-19 impact and massive restructuring; Goodwill impairment; Consolidation of global brands into 6 groups,https://www.group.dentsu.com/en/ir/library/pdf/result/2020_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2020_4q_presentation_en.pdf,Net loss includes impairment.
Dentsu,2019,JPY,1047833,3.3,135000,12.9,6202,23.5,95000,2850000,750000,330000,580000,800000,63000,Acquisition of E-Nor; Shift to pure holding company (Dentsu Group Inc.); Overseas growth outperforming Japan,https://www.group.dentsu.com/en/ir/library/pdf/result/2019_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2019_4q_presentation_en.pdf,
Dentsu,2018,JPY,1018500,3.4,155000,15.2,90312,320.5,110000,2750000,720000,300000,480000,820000,62000,Transition to integrated growth solutions; Expansion of Merkle capabilities; Focus on CXM,https://www.group.dentsu.com/en/ir/library/pdf/result/2018_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2018_4q_presentation_en.pdf,
Dentsu,2017,JPY,928841,0.1,162000,17.4,105476,375.8,105000,2550000,680000,280000,352,800000,60000,Workplace reform in Japan; Expansion of DAN networks; Focus on digital acceleration,https://www.group.dentsu.com/en/ir/library/pdf/result/2017_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2017_4q_presentation_en.pdf,
Dentsu,2016,JPY,838400,5.1,155000,18.5,83501,296.2,98000,2250000,620000,250000,1244,780000,55000,Acquisition of Merkle; DAN performance strength; Digital revenue exceeding 35%,https://www.group.dentsu.com/en/ir/library/pdf/result/2016_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2016_4q_presentation_en.pdf,
Dentsu,2015,JPY,818600,7.3,148000,18.1,81190,288.5,95000,2150000,600000,220000,1872,650000,45000,Post-Aegis integration synergies; Strong growth in APAC and EMEA; Strategic focus on data-driven assets,https://www.group.dentsu.com/en/ir/library/pdf/result/2015_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2015_4q_presentation_en.pdf,
Dentsu,2014,JPY,679100,5.8,118000,17.4,72345,257.4,85000,1950000,550000,1800,-985,600000,40000,Success of DAN international network; Tokyo 2020 sponsorship wins; Global transformation phase,https://www.group.dentsu.com/en/ir/library/pdf/result/2014_4q_summary_en.pdf,https://www.group.dentsu.com/en/ir/library/pdf/result/2014_4q_presentation_en.pdf,
"""

df = pd.read_csv(io.StringIO(data))

# Add new columns
df['goodwill_net'] = None
df['net_working_capital'] = None
df['annual_report_summary'] = None

# Update values for 2024
df.loc[df['fiscal_year'] == 2024, 'goodwill_net'] = 697052
df.loc[df['fiscal_year'] == 2024, 'net_working_capital'] = 109960
df.loc[df['fiscal_year'] == 2024, 'annual_report_summary'] = \"\"\"In 2024, Dentsu accelerated its transformation efforts, focusing on making the 'One Dentsu' model fully operational. The strategic priority shifted toward 'IT Modernization' and the rapid integration of Generative AI across all service lines to drive efficiency and innovation. The group rebranded its offering as a 'Client-Centric' model, leveraging unified capabilities across creative, media, and technology. However, the year was marked by significant financial challenges in the International markets. While Japan remained a resilient growth engine, prolonged recovery in key regions such as DACH and parts of APAC led to a massive JPY 210.1 billion goodwill impairment loss in the fourth quarter. This non-cash charge reflected a cautious adjustment of medium-term growth expectations for these regions. Despite this, the group finalized the integration of Tag, which became the cornerstone of a new global production offering. Strategic efforts also included the aggressive divestment of non-core strategic shareholdings to optimize the balance sheet and fund increased shareholder returns. Management’s message throughout 2024 emphasized that while the transformation was painful, the 'One Dentsu' structure provided the necessary foundation to capture the convergence of marketing and technology in 2025 and beyond.\"\"\"

# Update values for 2023
df.loc[df['fiscal_year'] == 2023, 'goodwill_net'] = 907152
df.loc[df['fiscal_year'] == 2023, 'net_working_capital'] = 199647
df.loc[df['fiscal_year'] == 2023, 'annual_report_summary'] = \"\"\"Dentsu Group’s 2023 strategy was defined by the initiation of the 'One Dentsu' global management structure. This fundamental shift aimed to simplify the organization by dissolving the traditional four-region model in favor of a unified global leadership team under CEO Hiroshi Igarashi. Financially, the year highlighted a stark contrast between Dentsu Japan and the International business. Dentsu Japan performed robustly, achieving 1.6% organic growth, bolstered by high demand for Customer Transformation & Technology (CT&T) services. Conversely, the International segment struggled with a -4.9% organic growth, impacted by a slowdown in spending from technology sector clients and underperformance in the Customer Experience Management (CXM) service line. In response, the group began structural reforms to protect margins and recorded a ¥57.1 billion goodwill impairment in EMEA. A pivotal strategic move was the acquisition of Tag, a global leader in creative production, to scale the group’s content transformation capabilities.\"\"\"

# Update for other years (2014-2022)
goodwill_map = {2022: 766134, 2021: 697638, 2020: 636801, 2019: 752063, 2018: 739267, 2017: 730735, 2016: 742433, 2015: 601988, 2014: 553039}
nwc_map = {2022: 511700, 2021: 505190, 2020: 453347, 2019: 660322, 2018: 681891, 2017: 599959, 2016: 512399, 2015: 396117, 2014: 364861}

for year in range(2014, 2023):
    df.loc[df['fiscal_year'] == year, 'goodwill_net'] = goodwill_map[year]
    df.loc[df['fiscal_year'] == year, 'net_working_capital'] = nwc_map[year]

# Add specific summaries for 2020-2022
df.loc[df['fiscal_year'] == 2022, 'annual_report_summary'] = \"\"\"By 2022, CT&T reached 31% of revenue. The management message highlighted the total integration of Dentsu International and Dentsu Japan under a single global management structure, aiming to offer 'Integrated Growth Solutions' that combine creative, media, and data-driven technology globally.\"\"\"
df.loc[df['fiscal_year'] == 2021, 'annual_report_summary'] = \"\"\"Performance recovered sharply as the Group pivoted toward high-growth areas called 'Customer Transformation & Technology' (CT&T). Structural reform benefits and the sale of the Dentsu HQ building significantly improved the financial position.\"\"\"
df.loc[df['fiscal_year'] == 2020, 'annual_report_summary'] = \"\"\"The COVID-19 pandemic triggered the largest restructuring in Dentsu\'s history. Facing a global drop in ad spend, the Group recognized a 140B JPY impairment on goodwill. The strategy shifted to 'One Dentsu,' consolidating over 160 global brands into just 6 major leadership brands.\"\"\"

# Save to file
df.to_csv(\'/Users/koichirokondo/coding/agency financial data/dentsu_10y_timeseries.csv\', index=False)
print("Updated Dentsu CSV successfully.")
