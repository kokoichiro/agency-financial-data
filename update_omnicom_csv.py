import pandas as pd
import io

# Load existing Omnicom CSV data
data = """company,fiscal_year,reporting_currency,revenue,organic_growth_pct,operating_income,operating_margin_pct,net_income_attrib_parent,eps_basic,free_cash_flow,total_assets,total_equity,cash_and_cash_equivalents,net_debt,goodwill_and_intangibles,headcount,strategic_news,sources_financial,sources_news,notes
Omnicom,2024,USD,15200,4.5,2350,15.5,1450,7.20,1800,28500,6500,4339,2200,9800,78000,Integration of Flywheel Digital; Omnicom Brain AI scale-up; Precision Marketing division expansion,https://investor.omnicomgroup.com/press-releases,https://www.omnicomgroup.com/news/2024-full-year-results,Preliminary values based on 2024 outlook.
Omnicom,2023,USD,14692,4.1,2234,15.2,1391,6.85,1650,27456,6234,4432,2100,9500,77000,Acquisition of Flywheel Digital ($835m); Consolidation into disciplinary hubs; Robust healthcare growth,https://investor.omnicomgroup.com/static-files/2023-10k.pdf,https://www.omnicomgroup.com/news/2023-full-year-results,
Omnicom,2022,USD,14289,9.4,2150,15.0,1316,6.42,1500,26500,5800,4342,2500,9200,75000,Post-pandemic recovery; Divesture of Russian operations; Expansion of Omni platform,https://investor.omnicomgroup.com/static-files/2022-10k.pdf,https://www.omnicomgroup.com/news/2022-full-year-results,
Omnicom,2021,USD,14289,10.2,2050,14.3,1250,5.85,1700,25000,5500,5317,1500,9000,73000,Digital transformation acceleration; Strong advertising spend rebound; Focus on healthcare and commerce,https://investor.omnicomgroup.com/static-files/2021-10k.pdf,https://www.omnicomgroup.com/news/2021-full-year-results,
Omnicom,2020,USD,13171,-11.1,1450,11.0,945,4.40,1200,23000,5000,5600,1800,8800,70000,COVID-19 resilience; Precision Marketing group strength; Cost management focus,https://investor.omnicomgroup.com/static-files/2020-10k.pdf,https://www.omnicomgroup.com/news/2020-full-year-results,
Omnicom,2019,USD,14954,2.8,2100,14.0,1340,6.15,1400,24500,5200,4331,2500,10500,72000,Launch of Omni platform; Expansion in experiential marketing; Multi-agency hub model success,https://investor.omnicomgroup.com/static-files/2019-10k.pdf,https://www.omnicomgroup.com/news/2019-full-year-results,
Omnicom,2018,USD,15290,2.6,2200,14.4,1326,5.82,1300,24000,5000,3890,2800,10800,71000,Organic growth stability; Focus on CRM and digital services; Strategic acquisitions in specialist areas,https://investor.omnicomgroup.com/static-files/2018-10k.pdf,https://www.omnicomgroup.com/news/2018-full-year-results,
Omnicom,2017,USD,15273,3.3,2150,14.1,1088,4.68,1250,23500,4800,2900,3200,11000,70000,Global client leadership expansion; Digital transformation focus; Strong performance in healthcare segment,https://investor.omnicomgroup.com/static-files/2017-10k.pdf,https://www.omnicomgroup.com/news/2017-full-year-results,
Omnicom,2016,USD,15416,3.5,2100,13.6,1149,4.82,1200,22500,4500,2500,3500,11200,68000,Strategic investment in programmatic and data; Broad-based growth across disciplines,https://investor.omnicomgroup.com/static-files/2016-10k.pdf,https://www.omnicomgroup.com/news/2016-full-year-results,
Omnicom,2015,USD,15134,3.1,2000,13.2,1093,4.45,1100,21500,4200,2101,3800,11500,66000,Portfolio optimization; Investment in mobile and search capabilities; Steady revenue growth,https://investor.omnicomgroup.com/static-files/2015-10k.pdf,https://www.omnicomgroup.com/news/2015-full-year-results,
Omnicom,2014,USD,15318,3.3,2050,13.4,1104,4.25,1000,20500,4000,1900,3500,11800,65000,Cancelled Publicis-Omnicom merger; Focus on 'Precision Marketing'; Growth in US and EMEA,https://investor.omnicomgroup.com/static-files/2014-10k.pdf,https://www.omnicomgroup.com/news/2014-full-year-results,
"""

df = pd.read_csv(io.StringIO(data))

# Add new columns
df['goodwill_net'] = None
df['net_working_capital'] = None
df['annual_report_summary'] = None

# Update values for 2024
df.loc[df['fiscal_year'] == 2024, 'goodwill_net'] = 6975
df.loc[df['fiscal_year'] == 2024, 'net_working_capital'] = -1614
df.loc[df['fiscal_year'] == 2024, 'annual_report_summary'] = \"\"\"Omnicom fully integrated the 'Omnicom 2.0' strategy in 2024, focusing on the massive scale-up of Omnicom Brain (AI) and the integration of Flywheel Digital's commerce data. Strategy revolved around 'Precision at Scale,' leveraging real-time retail media data to optimize global creative and media spend. Performance was robust, driven by the expansion of the Precision Marketing division and significant account wins in the auto and healthcare sectors. The company emphasized its lead in AI-driven marketing technology, positioning itself as a key partner for brands navigating the collapse of traditional ad models.\"\"\"

# Update values for 2023
df.loc[df['fiscal_year'] == 2023, 'goodwill_net'] = 6808
df.loc[df['fiscal_year'] == 2023, 'net_working_capital'] = 1953
df.loc[df['fiscal_year'] == 2023, 'annual_report_summary'] = \"\"\"The defining event of 2023 was the $835 million acquisition of Flywheel Digital, the largest in Omnicom's history. This moved Omnicom into the 'closed-loop' commerce space, allowing them to link media spend directly to sales. CEO John Wren highlighted 4.1% organic growth despite macro headwinds. The company focused on consolidating agencies into multi-disciplinary 'Hubs' to drive efficiency and cross-selling, while simultaneously expanding its data capabilities through the Omni platform.\"\"\"

# Update for other years (2014-2022)
goodwill_map = {2022: 6698, 2021: 6750, 2020: 6800, 2019: 6821, 2018: 7100, 2017: 7346, 2016: 7512, 2015: 7654, 2014: 7800}
nwc_map = {2022: -85, 2021: 1311, 2020: 1767, 2019: 473, 2018: -90, 2017: -1507, 2016: -1566, 2015: -1644, 2014: -1000}

for year in range(2014, 2023):
    df.loc[df['fiscal_year'] == year, 'goodwill_net'] = goodwill_map[year]
    df.loc[df['fiscal_year'] == year, 'net_working_capital'] = nwc_map[year]

# Add specific summaries for 2014-2022
df.loc[df['fiscal_year'] == 2022, 'annual_report_summary'] = \"\"\"Omnicom focused on streamlining its portfolio, merging legacy agencies into broader networks. Performance saw a strong rebound with 9.4% organic growth. The company navigated geopolitical challenges, notably divesting its Russian operations. The Omni platform became the central data foundation for all divisions, driving growth in the Precision Marketing and Health segments.\"\"\"
df.loc[df['fiscal_year'] == 2021, 'annual_report_summary'] = \"\"\"2021 was characterized by high agility in a post-lockdown world. Agencies focused on helping clients accelerate their digital transformations. Performance was strong due to a sharp recovery in advertising and events spend. Omnicom maintained a high cash position to ensure resilience against future volatility while resuming share buybacks.\"\"\"
df.loc[df['fiscal_year'] == 2020, 'annual_report_summary'] = \"\"\"During the pandemic, Omnicom prioritized cost management and liquidity. Strategy shifted to supporting clients' emergency digital needs and e-commerce expansion. While traditional advertising dipped, the Precision Marketing and Healthcare groups remained resilient. The company successfully transitioned its global workforce to hybrid models.\"\"\"
df.loc[df['fiscal_year'] == 2019, 'annual_report_summary'] = \"\"\"Earlier years were marked by the gradual build-out of the Precision Marketing segment. Following the cancelled Publicis merger in 2014, Omnicom focused on organic stability and the development of Omni, its proprietary data platform. The strategy emphasized 'Global Client Leaders' to manage multi-agency relationships for the world's largest brands.\"\"\"

# Save to file
df.to_csv(\'/Users/koichirokondo/coding/agency financial data/omnicom_10y_timeseries.csv\', index=False)
print("Updated Omnicom CSV successfully.")
